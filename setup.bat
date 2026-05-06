@echo off
C:\Users\Panchami\AppData\Local\Programs\Python\Python313\python.exe -m pip install fastapi "uvicorn[standard]" google-generativeai python-dotenv python-multipart
echo.
echo All dependencies installed. Starting server...
C:\Users\Panchami\AppData\Local\Programs\Python\Python313\python.exe -m uvicorn main:app --reload --port 8000
