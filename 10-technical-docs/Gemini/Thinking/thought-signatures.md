# Gemini thought signatures

A signature is opaque continuation data from the model, not text to display, an authorization token or a substitute for a tool result. Keep it with the conversation and response element that supplied it. Do not decode, modify or transfer it between sessions.

## Which history do you own?

- **Stateful Interactions:** when the service stores the interaction, continue the same interaction chain using the supported SDK mechanism. The service carries the reasoning context. Check the host's retention policy before enabling storage.
- **Stateless Interactions:** preserve the ordered steps the API requires for continuation, including returned thought steps. Do not attach their signatures to text or tool calls by hand.
- **GenerateContent:** prefer the SDK's chat history. If managing content manually, replay original model parts in order with their signatures intact before the matching function responses. Do not merge parts or recreate the model turn from display text.

## Verify a round trip

Use a recorded synthetic tool request and response. Serialize and reload the conversation, then compare the order, part boundaries, signature bytes and tool call identifiers with the original. Ensure the renderer and diagnostic logs expose none of the opaque data. If history is incomplete, restart the interaction rather than fabricating state.

Check the [current provider contract](https://aistudio.google.com/docs/thought-signatures) for the selected API and model. For thinking configuration see the [separate thinking guide](thinking.md).
