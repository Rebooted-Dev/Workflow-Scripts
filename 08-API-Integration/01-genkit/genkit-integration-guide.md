# Genkit integration guide

## Plan the boundary

Use Genkit on the server. Check the host lockfile for compatible versions of `genkit` and `@genkit-ai/google-genai`. The example assumes the JavaScript Genkit 1.x API with the Google AI plugin. Verify exports against the installed types before adapting it. Keep provider credentials in the server's secret store.

## Implementation

```js
import { genkit, z } from 'genkit';
import { googleAI } from '@genkit-ai/google-genai';

const ai = genkit({ plugins: [googleAI()] });
const modelId = process.env.GENKIT_MODEL_ID?.trim();
if (!modelId) throw new Error('Configure a supported Google AI model ID');

export const summarize = ai.defineFlow(
  {
    name: 'summarize',
    inputSchema: z.string().trim().min(1).max(4000),
    outputSchema: z.string().trim().min(1),
  },
  async (source) => {
    const response = await ai.generate({
      model: googleAI.model(modelId),
      prompt: `Summarize the following text:\n${source}`,
    });
    return response.text;
  },
);
```

`GENKIT_MODEL_ID` is an application setting, not an SDK default. Supply the plugin's bare model ID from trusted server configuration. The flow is not an HTTP endpoint. Authenticate callers, enforce authorization, request size and rate limits, then call `await summarize(source)` in the server handler. Return only the result as JSON; map errors to a generic failure with a request ID.

## Browser rendering

Treat model output as untrusted text. In the browser, pass an ordinary display element such as a paragraph and the decoded result:

```js
function renderSummary(element, text) {
  element.textContent = text;
}
```

For streamed responses, accumulate decoded text in order and render the cumulative string the same way. Do not interpret chunks as markup. If rich text is required, sanitize the **parsed HTML** with a maintained sanitizer such as DOMPurify and a restrictive allowlist before rendering; filtering Markdown input alone is insufficient.

## Troubleshooting

Run the host type check and test with a stubbed provider before any paid call. Cover blank and oversized input, empty output, denied access and provider timeout. Verify markup displays literally. For missing exports, compare the installed SDK and plugin versions rather than mixing examples from different plugin generations. For access errors, check server credential availability and model permissions without logging credentials or prompts.

See the [API integration index](../README.md) and [pre-deployment security checklist](../../07-deployment/08a-pre-deployment-security-check.md).
