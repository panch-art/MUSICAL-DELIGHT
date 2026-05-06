# Music AI Chatbot

A mobile-first, conversational AI assistant focused exclusively on music discovery, theory, and recommendations. Powered by `gemini-2.5-flash-lite` via FastAPI, with a clean and responsive UI.

## Features

- **Topic-Specialized Chat:** Asks and answers questions strictly within the music domain.
- **Vision Support:** Upload music-related images (album art, DAW screenshots, sheet music) and discuss them with the AI.
- **Markdown Rendering:** Beautifully renders the AI's responses with rich text formatting.
- **Graceful Error Handling:** Provides user-friendly messages for rate limits (429) and displays specific API/auth errors for easy debugging.
- **Responsive UI:** A modern, mobile-optimized design with smooth typing indicators and real-time validation.

## Prerequisites

- Python 3.11+
- A Google Gemini API Key

## Setup & Installation

1. **Clone the repository and navigate into the directory.**
   Ensure you're in the project root containing `main.py` and `requirements.txt`.

2. **Install the dependencies:**
   ```bash
   C:\Users\Panchami\AppData\Local\Programs\Python\Python313\python.exe -m pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the project root and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_key_here
   ```

## Running the App

Run the application locally using the provided setup script or via the full Python path:

**Option 1: Using the setup script**
Double-click `setup.bat` or run it from PowerShell:
```powershell
.\setup.bat
```

**Option 2: Running manually**
```bash
C:\Users\Panchami\AppData\Local\Programs\Python\Python313\python.exe -m uvicorn main:app --reload --port 8000
```

Once started, open your browser to [http://localhost:8000](http://localhost:8000).

## Note on Free Tier Limits

If you are using the free tier of the Gemini API, be aware of the following limits:
- 15 Requests Per Minute (RPM)
- 1,000 Requests Per Day (RPD)

The application includes built-in retry logic for rate limits. If you exceed the rate limit temporarily, the app will try to wait 2 seconds and retry. If it still fails, it will display a friendly "I'm a bit busy right now — try again in a moment!" message rather than a generic error.
