# Fix Codex canary mixed-command false failure
**Date:** 2026-11-29
**Type:** fixed

A command read the guide but exited 1 because a second file was missing. Accept guide marker evidence independently of overall command status; keep the trace outside the test workspace. Regression selftest covers mixed success.
