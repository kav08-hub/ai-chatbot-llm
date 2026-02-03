import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbot")

st.title("🤖 AI Chatbot Using LLMs")

user_input = st.text_input("Ask your question:")

if st.button("Send"):
    if user_input.strip():
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": user_input}
        )
        st.success(response.json()["reply"])
    else:
        st.warning("Please enter a message")