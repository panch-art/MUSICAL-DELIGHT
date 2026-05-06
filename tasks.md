# Build Tasks — Music AI Chatbot

Complete these tasks in order. Each task is small and self-contained.

---

1. **Create project folder and `requirements.txt`.** Create a folder named `music-ai`. Inside it, create `requirements.txt` containing: `fastapi`, `uvicorn[standard]`, `google-generativeai`, `python-dotenv`, `python-multipart`. Run `pip install -r requirements.txt`.

2. **Create `.env` and load API key.** Create a `.env` file in the project root with the line `GEMINI_API_KEY=your_key_here`. In `main.py`, use `python-dotenv` to load this file and configure the Gemini client with `genai.configure(api_key=os.getenv("GEMINI_API_KEY"))`.

3. **Scaffold the FastAPI app and serve `code.html` at `/`.** Create `main.py` with a FastAPI instance. Add a `GET /` route that reads and returns `code.html` as an `HTMLResponse`. Confirm the page loads at `http://localhost:8000` with `uvicorn main:app --reload --port 8000`.

4. **Implement the `/chat` POST endpoint.** Accept a JSON body with `message` (str) and `history` (list of `{role, parts}` dicts). Use `gemini-2.5-flash-lite` with the music-scoped system instruction, start a chat session with the provided history, send the message, and return `{"reply": response_text}`.

5. **Add distinct error handling to `/chat`.** Catch `ResourceExhausted` (429) — sleep 2 seconds, retry once, then return the friendly busy message if still failing. Catch `PermissionDenied` and `GoogleAPIError` separately and return `{"reply": f"API error: {str(e)}"}` so the actual error is visible. Catch all other exceptions, log them, and return a generic retry message.

6. **Implement the `/vision` POST endpoint.** Accept `multipart/form-data` with an `image` file field and optional `message` text field. Read the image bytes, pass them to `gemini-2.5-flash-lite` with a prompt that first checks if the image is music-related, then answers the user's question if it is. Apply the same error handling pattern from Task 5.

7. **Remove all demo/placeholder content from `code.html`.** Delete the hardcoded bot greeting bubble, the user message bubble, the bot response bubble with the inline image card (Deep Focus Mix), and the pre-filled input value (`"Hello! Can you suggest some upbeat tracks?"`). The `<main>` chat canvas should be empty on load and the input field should be blank.

8. **Add `marked.js` via CDN and wire up the Send button.** Inject `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` into `<head>`. Write a `renderMessage(role, text)` function that appends a correctly-styled bubble to `<main>`: for bot messages use `bubble.innerHTML = marked.parse(text)`; for user messages use `bubble.textContent = text`. This ensures Gemini's Markdown (`**bold**`, `*italic*`, lists) renders as formatted HTML and never appears as raw symbols.

9. **Add the empty-send guard.** Listen to the `input` event on the text field. Disable the Send button whenever `input.value.trim() === ''` and enable it otherwise. Set the button to `disabled` in the HTML by default so it starts disabled on page load. Also prevent form submission on Enter key when the input is empty.

10. **Wire the Send button to `/chat` with conversation history.** Maintain a `conversationHistory` array in JS. On send: append the user message to history and the DOM, POST `{message, history}` to `/chat`, show a typing indicator while waiting, then on response remove the indicator, render the bot reply with `marked.parse`, append it to history, and re-enable Send. Handle `fetch` errors by displaying the error text as a bot message.

11. **Wire the `+` (attachment) button to `/vision`.** Attach a hidden `<input type="file" accept="image/*">` to the DOM. Clicking the `+` button triggers it. On file selection, build a `FormData` object with the image (and optional message from the input field), POST to `/vision`, and render the response as a bot message using `renderMessage`.

12. **Handle 429 (rate limit) in the frontend.** If the `/chat` or `/vision` fetch returns a reply containing the busy message text, display it in a bot bubble styled slightly differently (e.g., using `outline-variant` border) to signal it is a system notice, not an AI response.

13. **Test error paths explicitly.** Temporarily set an invalid API key in `.env` and confirm the chat shows the actual API error message (not the generic busy message). Restore the key. Then send messages rapidly to trigger a 429 and confirm the retry and friendly message work correctly.

14. **Write `README.md` with setup and run instructions.** Include: Python version requirement (3.11+), installation steps (`pip install -r requirements.txt`), `.env` setup, the exact run command (`uvicorn main:app --reload --port 8000`), and a note about the 15 RPM / 1000 RPD free tier limits and what the 429 message means.
