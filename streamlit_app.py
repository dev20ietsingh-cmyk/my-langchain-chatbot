# streamlit_app.py
# This creates a webpage chat interface for your chatbot

import streamlit as st
from chatbot import Chatbot

# ── PAGE SETTINGS ──────────────────────────────────────────
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My First AI Chatbot")
st.caption("Powered by LangChain + Groq + Created By Devi Singh")

# ── CREATE CHATBOT (only once per session) ─────────────────
# st.session_state keeps things in memory while the page is open
# Without this, the bot would forget everything on each message
if "bot" not in st.session_state:
    st.session_state.bot = Chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = []   # Stores chat history for display

# ── SHOW PAST MESSAGES ─────────────────────────────────────
# Loop through all past messages and display them as chat bubbles
for message in st.session_state.messages:
    with st.chat_message(message["role"]):   # "user" or "assistant"
        st.markdown(message["content"])

# ── HANDLE NEW MESSAGE ─────────────────────────────────────
# st.chat_input shows the text box at the bottom of the page
user_input = st.chat_input("Type your message here...")

if user_input:

    # Show user message as a chat bubble immediately
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get bot reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):   # Shows a loading spinner
            response = st.session_state.bot.chat(user_input)
        st.markdown(response)

    # Save bot reply to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

# ── SIDEBAR WITH CONTROLS ──────────────────────────────────
with st.sidebar:
    st.header("Controls")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.bot.clear_memory()
        st.rerun()   # Refresh the page

    st.divider()
    st.caption(f"Messages in memory: {len(st.session_state.messages)}")
    st.caption("Built with LangChain + Streamlit")