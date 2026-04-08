import streamlit as st
from groq import Groq 

# --- page config ---------
st.set_page_config(
    page_title="Groq Chatbox",
    page_icon="🎨",
    layout="centered",
)

#-- title --------
st.title("🎨 Groq Chatbox")
st.caption("A simple chatbox powered by Groq API - built with python + streamlit")

#-- sidebar : API key + model picker -------
with st.sidebar:
    st.header("🔧 Setup")

    api_key = st.text_input(
        "Groq API key",
        type="password",
        placeholder="gsk_...",
        help="Get your free at https://console.groq.com"
    )

    model = st.selectbox(
        "Model",
        options=[
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
            "gemma2-9bit",
        ],
        help="All models are free on groq!"
    )

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
    **How to get a free API key:**

    1. Go to https://console.groq.com  
    2. Sign up / Log in  
    3. Click **API Keys → Create key**  
    4. Paste it above 👆  
    """)

# Session state: store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Type a message...")

if user_input:

    # Guide: check API key is set
    if not api_key:
        st.error("⚠️ please enter your groq API key in the sidebar first.")
        st.stop()

    # 1. Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2. Call Groq API
    client = Groq(api_key=api_key)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "you are a helpful assistant."},
                    *st.session_state.messages,
                ],
            )

            reply = response.choices[0].message.content
            st.markdown(reply)

    # 3. Save assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply})