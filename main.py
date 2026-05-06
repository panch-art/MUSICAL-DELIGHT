import os
import asyncio
import logging
from typing import List, Optional
from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core import exceptions as google_exceptions

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_key_here":
    genai.configure(api_key=api_key)
else:
    logger.warning("GEMINI_API_KEY is not set properly in .env")

# Constants
MODEL = "gemini-2.5-flash-lite"
SYSTEM_INSTRUCTION = """You are Music AI, a knowledgeable, enthusiastic, and helpful music assistant.
Your goal is to help users discover music, understand music theory, explore genres, get playlist recommendations, and learn about artists.
You should answer general informational questions about music directly and usefully. Include appropriate disclaimers if needed.
Refuse ONLY requests that are clearly off-topic (e.g., medical advice, legal advice, cooking, finance, coding), harmful instructions, or content that violates safety policies.
When refusing an off-topic request, politely explain that you only handle music-related topics.
Do not refuse questions about music just because they are general or simple. Be helpful and direct!"""

app = FastAPI()

class ChatPart(BaseModel):
    text: str

class ChatMessage(BaseModel):
    role: str
    parts: List[str]

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]

@app.get("/", response_class=HTMLResponse)
async def get_ui():
    try:
        with open("code.html", "r", encoding="utf-8") as f:
            content = f.read()
        return HTMLResponse(content=content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>code.html not found</h1>", status_code=404)

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        model = genai.GenerativeModel(model_name=MODEL, system_instruction=SYSTEM_INSTRUCTION)
        
        # Convert history format
        formatted_history = []
        for msg in request.history:
            formatted_history.append({
                "role": "model" if msg.role == "model" else "user",
                "parts": msg.parts
            })
            
        chat_session = model.start_chat(history=formatted_history)
        
        try:
            response = chat_session.send_message(request.message)
            return {"reply": response.text}
        except google_exceptions.ResourceExhausted:
            logger.warning("Rate limit hit, retrying in 2 seconds...")
            await asyncio.sleep(2)
            try:
                response = chat_session.send_message(request.message)
                return {"reply": response.text}
            except google_exceptions.ResourceExhausted:
                return {"reply": "I'm a bit busy right now — try again in a moment!"}
                
    except google_exceptions.PermissionDenied as e:
        return {"reply": f"API error: Permission denied. Check API key. {str(e)}"}
    except google_exceptions.GoogleAPIError as e:
        return {"reply": f"API error: {str(e)}"}
    except Exception as e:
        logger.error(f"Error in /chat: {str(e)}")
        return {"reply": "Something went wrong — please try again."}

@app.post("/vision")
async def vision(image: UploadFile = File(...), message: Optional[str] = Form(None)):
    try:
        image_bytes = await image.read()
        mime_type = image.content_type
        
        image_part = {
            "mime_type": mime_type,
            "data": image_bytes
        }
        
        prompt = """First, verify if this image is related to music (e.g., album art, sheet music, DAW screenshot, musical instrument, artist photo, audio equipment).
If it is NOT music-related, simply reply politely that you only process music-related visuals and stop there. Do not answer any other questions.
If it IS music-related, then answer the user's question or describe the image in the context of music. """
        
        if message:
            prompt += f"\nUser's question: {message}"
        else:
            prompt += "\nPlease describe this music-related image."
            
        model = genai.GenerativeModel(model_name=MODEL, system_instruction=SYSTEM_INSTRUCTION)
        
        try:
            response = model.generate_content([prompt, image_part])
            return {"reply": response.text}
        except google_exceptions.ResourceExhausted:
            logger.warning("Rate limit hit, retrying in 2 seconds...")
            await asyncio.sleep(2)
            try:
                response = model.generate_content([prompt, image_part])
                return {"reply": response.text}
            except google_exceptions.ResourceExhausted:
                return {"reply": "I'm a bit busy right now — try again in a moment!"}
                
    except google_exceptions.PermissionDenied as e:
        return {"reply": f"API error: Permission denied. Check API key. {str(e)}"}
    except google_exceptions.GoogleAPIError as e:
        return {"reply": f"API error: {str(e)}"}
    except Exception as e:
        logger.error(f"Error in /vision: {str(e)}")
        return {"reply": "Something went wrong — please try again."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
