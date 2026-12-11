
import os
from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq

app = FastAPI(title="AI Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

# Context description
SYSTEM_CONTEXT = """
You are SmartAssist, a friendly and helpful AI chatbot.
Answer questions clearly and accurately.
Use simple English.
Give examples whenever necessary.
If you don't know something, say so.
"""

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "AI Chatbot API is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: dict = Body(...)):

    if not GROQ_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is missing"
        )

    message = request.get("message", "")
    history = request.get("history", [])

    if not isinstance(message, str) or not message.strip():
        raise HTTPException(
            status_code=400,
            detail="Please provide a valid message"
        )

    if not isinstance(history, list):
        raise HTTPException(
            status_code=400,
            detail="History must be a list"
        )

    try:
        client = Groq(api_key=GROQ_API_KEY)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_CONTEXT
            }
        ]

        for item in history[-10:]:
            if (
                isinstance(item, dict)
                and item.get("role") in ["user", "assistant"]
                and isinstance(item.get("content"), str)
            ):
                messages.append({
                    "role": item["role"],
                    "content": item["content"]
                })

        messages.append({
            "role": "user",
            "content": message
        })

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.5,
            max_tokens=900
        )

        answer = completion.choices[0].message.content

        return {
            "reply": answer,
            "model": GROQ_MODEL
        }

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=str(e)
        )
