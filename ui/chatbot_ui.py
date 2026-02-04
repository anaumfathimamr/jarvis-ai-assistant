import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
from app.main import run_jarvis

st.set_page_config(
    page_title="JARVIS Assistant",
    page_icon="🏛️",
    layout="centered"
)

st.title("🏛️ DiligentRC Assistant")
st.caption("AI-powered Risk & Compliance Knowledge Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask about risk, compliance, or governance...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    response = run_jarvis(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
    with st.chat_message("assistant"):
        st.markdown(response)
