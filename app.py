import streamlit as st
from google import genai

st.title("My AI Chatbot")

if "chat" not in st.session_state:
    st.session_state.client = genai.Client()
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash")
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

if prompt := st.chat_input("Ask me anything"):
    st.chat_message("user").write(prompt)
    try:
        reply = st.session_state.chat.send_message(prompt).text
        st.chat_message("assistant").write(reply)
        st.session_state.history += [("user", prompt), ("assistant", reply)]
    except Exception:
        st.warning("The AI is busy. Please try again in a minute.")
