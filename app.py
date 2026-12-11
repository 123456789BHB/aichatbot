import os
import requests
import streamlit as st

st.set_page_config(page_title="SmartAssist AI Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 SmartAssist AI Chatbot")
st.caption("A conversational AI assistant powered by Streamlit, FastAPI and Groq.")

# Local development uses localhost. Streamlit Cloud uses the secret below.
API_URL = st.secrets.get("BACKEND_URL", os.getenv("BACKEND_URL", "http://127.0.0.1:8000")).rstrip("/")

with st.sidebar:
    st.subheader("About this project")
    st.write("Frontend: Streamlit")
    st.write("Backend: FastAPI")
    st.write("LLM provider: Groq")
    st.divider()
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption("The Groq API key is stored on the backend, not in this frontend.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")
if prompt:
    # Show and save the user's message.
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Send previous turns (excluding the latest message) to FastAPI.
    history = st.session_state.messages[:-1]
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"message": prompt, "history": history},
                    timeout=90,
                )
                if response.ok:
                    data = response.json()
                    answer = data["reply"]
                    st.markdown(answer)
                    st.caption(f"Model: {data.get('model', 'Groq')}")
                else:
                    try:
                        detail = response.json().get("detail", response.text)
                    except ValueError:
                        detail = response.text
                    answer = f"Backend error ({response.status_code}): {detail}"
                    st.error(answer)
            except requests.exceptions.RequestException as exc:
                answer = (
                    "Could not connect to the backend. Check that FastAPI is running "
                    f"and BACKEND_URL is correct. Details: {exc}"
                )
                st.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
