# Gemini Live API

For real-time audio, choose the API and model together. Check the [official capability and transport table](https://aistudio.google.com/docs/live-api) against the installed SDK. Live Interactions can use WebRTC or WebSocket for supported models. `BidiGenerateContent` uses WebSocket and a different message protocol. Do not mix their session setup, events or tokens.

1. Decide where audio crosses the trust boundary. Obtain consent before opening a microphone. For server-to-server use, keep credentials on the backend. For direct client connections, authenticate the user and mint a scoped, short-lived token on the backend using the selected API's token flow. Never send a long-lived provider key to a client.
2. Match the negotiated audio format and sample rate. Start transmission only when the session is ready. Handle input, response, interruption and error events separately. On interruption discard queued playback for the interrupted response.
3. Bound session lifetime and retries. When the user stops, release the microphone, playback buffers and connection. Log event types and timing, not audio, transcripts or tokens.

Before a live call, replay synthetic ready, interruption, expired-token and disconnect events. Check that no audio is sent after stop, that stale playback stays silent, and that reconnect requires a valid session.
