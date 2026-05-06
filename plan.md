# Implementation Plan — Music AI Chatbot

## Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python) |
| Frontend | Vanilla JS — `code.html` used as-is, no redesign |
| AI Model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| API Key | `GEMINI_API_KEY` loaded from `.env` file in project root |
| Markdown rendering | `marked.js` via CDN (injected into `code.html`) |
| Server | Uvicorn (ASGI), port 8000 |

---

## Project Structure

```
music-ai/
├── main.py              # FastAPI app — all backend logic
├── code.html            # UI (served at /)
├── .env                 # GEMINI_API_KEY=your_key_here
├── requirements.txt     # Python dependencies
└── README.md            # Setup instructions
```

---

## Components — Build Order

### 1. Environment & Dependencies
Set up the project folder. Create `requirements.txt`:
```
fastapi
uvicorn[standard]
google-generativeai
python-dotenv
python-multipart
```
Create `.env` with `GEMINI_API_KEY=<key>`. Load it in `main.py` using `python-dotenv`.

### 2. FastAPI App Skeleton (`main.py`)
- Import FastAPI, load env, initialize the Gemini client with `google.generativeai.configure(api_key=...)`.
- Mount `code.html` as a static file served at `GET /`.
- Define the model constant: `MODEL = "gemini-2.5-flash-lite"`.

### 3. System Instruction
Define a system instruction string that scopes the bot to music topics. The instruction must:
- Allow helpful answers to general music questions with appropriate disclaimers.
- Refuse only off-topic queries, harmful content, or prescription-level advice (not applicable to music, but the pattern applies to safety).
- Establish persona: "You are Music AI, a knowledgeable and enthusiastic music assistant."

### 4. `/chat` POST Endpoint
- **Input:** JSON body `{ "message": str, "history": list[dict] }` where history is `[{"role": "user"|"model", "parts": [str]}, ...]`.
- **Logic:** Instantiate `model.start_chat(history=history)`, call `chat.send_message(message)`.
- **Error handling:**
  - Catch `google.api_core.exceptions.ResourceExhausted` (429): sleep 2s, retry once. On second failure, return `{"reply": "I'm a bit busy right now — try again in a moment!"}`.
  - Catch `google.api_core.exceptions.PermissionDenied` and `google.generativeai.types.GoogleAPIError`: return `{"reply": f"API error: {str(e)}"}`.
  - Catch all other exceptions: log, return `{"reply": "Something went wrong — please try again."}`.
- **Output:** `{ "reply": str }`.

### 5. `/vision` POST Endpoint
- **Input:** `multipart/form-data` with field `image` (file upload) and optional field `message` (str).
- **Logic:**
  1. Read image bytes, detect MIME type.
  2. Send to Gemini with a two-part prompt: first ask the model to verify the image is music-related. If not, return a polite decline. If yes, answer the user's question about the image.
  3. Use `genai.GenerativeModel(MODEL).generate_content([image_part, prompt])` (non-chat, single-turn for vision).
- **Error handling:** Same pattern as `/chat`.
- **Output:** `{ "reply": str }`.

### 6. Frontend Wiring (`code.html` modifications)
All changes are additive JS injected into `code.html` — the HTML/CSS structure is **not** modified.

**a. Add marked.js CDN** in `<head>`:
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
```

**b. Remove demo content** — delete all hardcoded message bubbles and the demo image card from `<main>`. Keep only the time marker or remove it too. The chat canvas starts empty.

**c. Chat state** — maintain a JS array `conversationHistory = []` in the format the `/chat` endpoint expects.

**d. `renderMessage(role, text)` function** — creates a bubble div, sets `innerHTML = marked.parse(text)` for bot messages (so Markdown renders), sets `textContent = text` for user messages (no Markdown needed, prevents XSS). Appends to `<main>` and scrolls to bottom.

**e. Send handler** — on Send button click or Enter key:
1. Read and trim input value. If empty, return early (guard).
2. Call `renderMessage('user', text)`.
3. Push `{role: 'user', parts: [text]}` to `conversationHistory`.
4. Clear input, disable Send button, show a typing indicator bubble.
5. POST to `/chat` with `{message: text, history: conversationHistory}`.
6. On response: remove typing indicator, call `renderMessage('model', reply)`, push `{role: 'model', parts: [reply]}` to history, re-enable Send.
7. On fetch error: show error message in chat.

**f. Empty-send guard** — `input.addEventListener('input', () => { sendBtn.disabled = input.value.trim() === ''; })`. Send button starts disabled.

**g. Image upload handler** — wired to the "+" (`add_circle`) button. Opens a hidden `<input type="file" accept="image/*">`. On file select, POST to `/vision` as `multipart/form-data`. Render response as a bot message.

### 7. Typing Indicator
A simple animated bot bubble (three pulsing dots using CSS animation or Tailwind `animate-pulse`) shown while awaiting API response. Removed when the reply arrives.

### 8. README
Document: prerequisites (Python 3.11+), setup steps (`pip install -r requirements.txt`, create `.env`), run command (`uvicorn main:app --reload --port 8000`), and known limits (15 RPM free tier).

---

## Key Constraints

- **Do not redesign the UI.** `code.html` visual structure, colors, and layout are final. Only JS logic and marked.js CDN are added.
- **Empty messages must be blocked at the frontend.** The Send button must remain disabled when input is empty or whitespace-only.
- **Markdown must render.** `marked.parse()` must be called on every bot response before inserting into the DOM. Skipping this will cause raw `**bold**` text to appear.
- **Free tier limits:** 15 RPM, 1000 RPD, 1M token context window. The 429 retry logic is essential.
- **Model string:** Always use `"gemini-2.5-flash-lite"` exactly.
- **SDK reference:** https://ai.google.dev
