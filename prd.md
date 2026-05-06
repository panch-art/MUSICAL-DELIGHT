# Product Requirements Document — Music AI Chatbot

## Vision

Music AI is a mobile-first conversational assistant that helps users discover music, understand music theory, explore genres, get playlist recommendations, and learn about artists — all through a natural, flowing chat interface. The product bridges the gap between an intelligent recommendation engine and an educational music companion, delivering value whether a user wants background focus music or wants to understand why a chord progression sounds the way it does.

---

## Target User

- **Primary:** Music listeners aged 16–35 who want personalized recommendations and music discovery without wading through algorithm-heavy streaming apps.
- **Secondary:** Hobbyist musicians and students who want quick, conversational explanations of music theory, gear, or production concepts.
- **Context of use:** Mobile, single-handed, often while multitasking (commuting, studying, working out).

---

## Must-Have Features

### 1. Topic-Specialized Chat
- The bot answers questions within the **music domain**: recommendations, genres, artists, albums, music theory, music history, production basics, and music for specific moods/activities.
- Responses are helpful and direct. General informational questions (e.g., "What BPM is good for focus work?" or "What's the difference between lo-fi and ambient?") must receive real answers with appropriate disclaimers where relevant — not refusals.
- The bot should refuse only: requests that are clearly off-topic (e.g., medical or legal advice), harmful instructions, or content that violates safety policies.

### 2. Image Upload with Music-Topic Verification
- Users can attach an image (e.g., album art, a photo of sheet music, a screenshot of a DAW, a vinyl record) via the "+" button in the input bar.
- The backend sends the image to the Gemini vision endpoint and verifies it is music-related before responding.
- If the image is not music-related, the bot politely declines and explains it only processes music-related visuals.
- If the image is music-related, the bot describes, analyzes, or discusses it in context.

### 3. Markdown Rendering
- All bot responses must render Markdown properly (bold, italics, lists, code blocks). Gemini outputs Markdown natively; raw `**` and `*` symbols must never appear in the UI.

### 4. Empty-Send Guard
- The Send button must be disabled when the input field is empty or contains only whitespace. No empty messages can be submitted.

### 5. Graceful Error Handling
- **429 (Rate Limit):** Retry once after a 2-second delay. If still failing, display a friendly "I'm a bit busy right now — try again in a moment!" message.
- **403 / PermissionDenied / GoogleAPIError:** Show the actual error message in the chat (e.g., "API key is invalid or has no permissions for this project"). This must not be swallowed into a generic error — it is critical for debugging.
- **Other exceptions:** Log server-side and display "Something went wrong — please try again."

---

## Non-Goals

- **Not a streaming service.** The app does not play music. It recommends, describes, and discusses music. Playback UI elements in the current design are cosmetic/illustrative.
- **Not a social platform.** No user accounts, follows, or sharing features in v1.
- **Not a general-purpose assistant.** Off-topic queries (cooking, medicine, finance, code, etc.) are out of scope and should be politely declined.
- **Not a music metadata API.** Real-time track data (Spotify links, live charts, current chart positions) is not fetched from external APIs in v1 — Gemini's knowledge is the source.

---

## Success Criteria

| Metric | Target |
|---|---|
| Bot answers valid music questions correctly | ≥ 90% of test cases |
| Image upload correctly verifies music relevance | ≥ 85% accuracy |
| Empty-send guard prevents empty submissions | 100% |
| Markdown renders correctly in all bot bubbles | 100% |
| 429 errors surface friendly retry message | 100% |
| 403/API errors show actionable error text | 100% |
| Page loads and is interactive in < 2s on mobile | ✓ |
| App runs locally with a single `uvicorn` command | ✓ |
