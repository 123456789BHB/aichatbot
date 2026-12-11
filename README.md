# SmartAssist AI Chatbot

A simple AI chatbot with:
- Streamlit frontend (`app.py`)
- FastAPI backend (`main.py`)
- Groq chat completions API
- Conversation history and a system context prompt

## 1. Get a Groq API key
Create an API key from https://console.groq.com/keys.
Keep it private. Do not paste it into `app.py`, `main.py`, GitHub, or screenshots.

## 2. Run locally (Windows PowerShell)
Open this folder in VS Code, then run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file (not committed to Git) or set the key in the same PowerShell window:

```powershell
$env:GROQ_API_KEY="paste_your_real_key_here"
```

Terminal 1 - backend:
```powershell
uvicorn main:app --reload
```
Test `http://127.0.0.1:8000/health` and API docs at `http://127.0.0.1:8000/docs`.

Terminal 2 - frontend:
```powershell
streamlit run app.py
```

## 3. Deploy backend to Render
1. Push this project folder to a GitHub repository.
2. In Render, create **New + → Web Service** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables:
   - `GROQ_API_KEY` = your real Groq key
   - `GROQ_MODEL` = `llama-3.3-70b-versatile` (or a model currently enabled in your Groq console)
6. Deploy. Copy the service URL, e.g. `https://your-service.onrender.com`.
7. Test `https://your-service.onrender.com/health`.

## 4. Deploy frontend to Streamlit Community Cloud
1. In the Streamlit Community Cloud dashboard, create an app from the same GitHub repository.
2. Set the main file path to `app.py`.
3. In app settings → Secrets, add:

```toml
BACKEND_URL = "https://your-service.onrender.com"
```

4. Save/reboot the app. Open the Streamlit URL and test a question.

## Troubleshooting
- `GROQ_API_KEY is missing`: set it in Render environment variables, then redeploy/restart.
- Groq model error: choose a model available in your Groq console and set `GROQ_MODEL` in Render.
- Backend connection error: verify `BACKEND_URL` in Streamlit Secrets; it must be the Render URL, without `/chat`.
- Render cold start: the first request on a free service may take a little time.
- Never put the Groq API key in Streamlit secrets or frontend code; it belongs on Render only.
