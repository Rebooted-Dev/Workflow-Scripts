#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd -P)
script="$root/00-Meta-Workflow/00-orchestrator/orchestrator-review.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
tmp=$(pwd -P)
mkdir bin project
for tool in bash dirname python3; do ln -s "$(command -v "$tool")" "bin/$tool"; done
cat > bin/runner <<'EOF'
#!/bin/sh
set -eu
echo called >> "${0%/*}/called"
[ "$#" = 1 ] && [ "$1" = review-v1 ] && [ -z "${TEST_SECRET+x}" ] || exit 60
exec "${0%/*}/python3" -IB -c '
import json,os,sys
v=json.load(sys.stdin)
assert not os.listdir() and v["workflow"] and "stdout" in v["instructions"]
assert v["plan"] == "# Plan\n"
assert v["prompt"] == ("Review risks.\n" if v["focus"] == "performance" else None)
print("fixture findings")
sys.exit(int(v["model"].split("/")[1]))'
EOF
printf '%s\n' '#!/bin/sh' 'echo bypass >> "${0%/*}/called"; exit 64' > bin/opencode
chmod +x bin/runner bin/opencode
export WS_ISOLATION_RUNNER="$tmp/bin/runner" TEST_SECRET=secret
cd project
mkdir 'test plans'
plan='test plans/$(touch injected).md'
folder=${plan%.md}.reviews
echo '# Plan' > "$plan"
echo 'Review risks.' > 'custom prompt'
run() { PATH="$tmp/bin" bash "$script" "$plan" "$@"; }
reject() {
  local code=0
  : > ../bin/called
  run "$@" >/dev/null 2>&1 || code=$?
  if [[ $code != 2 || -s ../bin/called || -e injected ]]; then echo "unexpected result $code for $*" >&2; exit 1; fi
}
reject # no timeout
cat > ../bin/gtimeout <<'EOF'
#!/bin/sh
echo timer >> "${0%/*}/called"
[ "$1 $2 $3" = '-k 5s 12m' ] || exit 66
printf '%s\n' "${0##*/}" > "${0%/*}/wrapper"
shift 3
exec "$@"
EOF
chmod +x ../bin/gtimeout
WS_ISOLATION_RUNNER='' reject
WS_ISOLATION_RUNNER=runner reject
cp ../bin/runner runner
WS_ISOLATION_RUNNER="$PWD/runner" reject
for option in -m --model -o --output -t --timeout -f --focus -p --prompt; do
  reject "$option"
  reject "$option" ''
  reject "$option" --verbose
done
for value in 0 -1 1.5 abc '1s touch injected' 1441; do reject --timeout "$value"; done
reject --unknown
reject -f bogus
reject -f /../../../escape
reject -m '$(touch injected)'
reject -p missing
reject -p 'test plans'
reject -p "$tmp/bin/runner"
reject -o "$plan"
reject -o "$tmp/out.md"
reject -o "$folder/../out.md"
reject -o "$folder/out.json"
ln -s 'custom prompt' link
reject -p link
plan=link reject
plan="$tmp/bin/runner" reject
touch unreadable
chmod 000 unreadable
if [[ ! -r unreadable ]]; then reject -p unreadable; fi
[[ ! -e "$folder" ]]
ln -s ../.. "$folder"
reject -o "$folder/out.md"
[[ ! -e ../out.md ]]
unlink "$folder"
mkdir "$folder"
ln -s "$PWD/$plan" "$folder/status.json"
ln -s "$tmp/missing" "$folder/dangling.md"
ln "$plan" "$folder/alias.md"
reject -o "$folder/status.md"
reject -o "$folder/dangling.md"
reject -o "$folder/alias.md"
[[ ! -e "$folder/status.md" && ! -e ../missing ]]
unlink "$folder/alias.md"
ln -s "$tmp/missing" "$folder/alias.md"
reject -o "$folder/alias.md"
reject -o "$folder/status.md"
reject -o "$folder/dangling.md"
check() {
  local code=$1 state=$2 focus=$3 actual=0
  shift 3
  run -m "fixture/$code" -t 12 -f "$focus" "$@" || actual=$?
  [[ $actual == "$code" ]]
  local files=( "$folder"/*-"$focus"-review.md )
  if [[ $code != 0 ]]; then files=( "$folder/$code.md" ); fi
  [[ ${#files[@]} == 1 && $(cat "${files[0]}") == 'fixture findings' ]]
  python3 -IB - "${files[0]}" "$state" "$code" <<'PY'
import json,sys,pathlib
file=pathlib.Path(sys.argv[1])
v=json.loads(file.with_suffix('.json').read_text())
assert v['status']==sys.argv[2] and v['exit_code']==int(sys.argv[3])
assert v['output_file']==str(file.absolute()) and pathlib.Path(v['workflow_file']).is_file()
PY
  [[ $(cat "$plan") == '# Plan' && ! -e injected ]]
}
check 0 completed general
[[ $(cat ../bin/wrapper) == gtimeout ]]
cp ../bin/gtimeout ../bin/timeout
check 0 completed security
[[ $(cat ../bin/wrapper) == timeout ]]
check 0 completed architecture
check 0 completed performance -p 'custom prompt'
check 42 failed general -o "$folder/42.md"
check 124 timeout general -o "$folder/124.md"
check 137 timeout general -o "$folder/137.md"
reject -o "$folder/42.md"
echo 'Orchestrator review checks OK'
