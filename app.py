import streamlit as st
from db import init_db, save_message, load_history
from gemini_api import query_gemini

# Page settings
st.set_page_config(page_title="Demo Chatbot", page_icon="🤖", layout="wide")
st.title("🤖 Chat with Gemini (Google API + Postgres)")

# Initialize database
init_db()

# Load chat history into session
if "messages" not in st.session_state:
    st.session_state["messages"] = load_history()

# Display existing chat history
for role, message in st.session_state["messages"]:
    with st.chat_message(role):
        st.markdown(message)

# Take user input
if prompt := st.chat_input("Type your message..."):
    # Save user message
    st.session_state["messages"].append(("user", prompt))
    save_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get Gemini response
    response = query_gemini(prompt)
    st.session_state["messages"].append(("assistant", response))
    save_message("assistant", response)
    with st.chat_message("assistant"):
        st.markdown(response)
