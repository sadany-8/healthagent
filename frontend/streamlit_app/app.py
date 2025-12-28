import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="HealthCare AI Assistant",
    page_icon="🩺",
    layout="centered"
)

BACKEND_URL = "http://localhost:8000/api/question/ask"

st.markdown("""
<style>
body {
    background-color: #f8f9fc;
}

.chat-container {
    max-width: 900px;
    margin: auto;
}

.user-message {
    background: #667eea;
    color: white;
    padding: 14px 18px;
    border-radius: 18px;
    margin: 10px 0;
    text-align: right;
}

.ai-message {
    background: #ffffff;
    color: #333;
    padding: 14px 18px;
    border-radius: 18px;
    margin: 10px 0;
    border-left: 4px solid #667eea;
}

.timestamp {
    font-size: 0.75rem;
    color: #888;
    margin-top: 4px;
}

textarea {
    border-radius: 18px !important;
    border: 3px solid #e0e0e0 !important;
    padding: 1.2rem !important;
    font-size: 1.05rem !important;
    line-height: 1.7 !important;
}

textarea:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.25) !important;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

def ask_backend(question: str) -> str:
    try:
        response = requests.post(
            BACKEND_URL,
            json={"question": question},
            timeout=120
        )
        response.raise_for_status()
        data = response.json()
        return data.get("answer", "No answer returned.")
    except requests.exceptions.RequestException as e:
        return f"❌ Backend error: {e}"

st.title("🩺 HealthCare AI Assistant")
st.caption("Ask medical questions powered by AI + RAG")

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"""
            <div class="user-message">
                {msg["content"]}
                <div class="timestamp">{msg["timestamp"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div class="ai-message">
                {msg["content"]}
                <div class="timestamp">{msg["timestamp"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)

user_input = st.text_area(
    "",
    placeholder="اكتب سؤالك الطبي هنا بالتفصيل...:",
    height=120,
    key="user_input"
)

send_button = st.button(
    "Send 📤",
    use_container_width=True,
    type="primary",
    disabled=not user_input.strip()
)

if send_button and user_input.strip():

    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": datetime.now().strftime("%H:%M")
    })

    with st.spinner("HealthCare AI is thinking..."):
        response = ask_backend(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "timestamp": datetime.now().strftime("%H:%M")
    })

    st.rerun()
