# Technical Docs — Provider Reference Notes

Non-normative reference notes for the external provider APIs consumer projects use. These files document provider behavior; they never override a workflow rule or the shared contracts in [00-Meta-Workflow](../00-Meta-Workflow/README.md).

## Contents

| Area | Files |
|---|---|
| Gemini — text | [`Gemini/text-generation.md`](./Gemini/text-generation.md), [`Gemini/Interactions-api.md`](./Gemini/Interactions-api.md), [`Gemini/structured-output.md`](./Gemini/structured-output.md), [`Gemini/Token-counting.md`](./Gemini/Token-counting.md), [`Gemini/Thinking/thinking.md`](./Gemini/Thinking/thinking.md), [`Gemini/Background-execution.md`](./Gemini/Background-execution.md) |
| Gemini — compatibility | [`Gemini/OpenAI-Compatibility.md`](./Gemini/OpenAI-Compatibility.md) |
| Gemini — image | `Gemini/Image Generation/media-resolution.md`, `Gemini/Image Generation/image-understanding.md`, `Gemini/Image Generation/nano-banana.md` |

## Rules

- Vendor notes are evidence, not policy: cite them from a plan, research record or learning; do not promote them into stage-workflow rules.
- API details age quickly; re-check a note against the provider's current documentation before making a decision from it.
