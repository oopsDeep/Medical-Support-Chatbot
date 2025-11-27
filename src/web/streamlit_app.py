import sys
import os

#path
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from src.workflow.graph import build_graph


st.set_page_config(
    page_title="Medical Support Chatbot",
    page_icon="🤖",
    layout="wide",
)

st.title(" Medical Support Chatbot")
st.caption("Ask general health questions or describe your symptoms. "
           "The bot will answer safely and can collect your medical history.")


#   Session init  
if "graph_app" not in st.session_state:
    st.session_state.graph_app = build_graph()

if "chat_state" not in st.session_state:
    st.session_state.chat_state = {"done": False}

if "messages" not in st.session_state:
    st.session_state.messages = []


#   Sidebar info  
with st.sidebar:
    st.subheader("Session")
    if st.button("🔄 Reset conversation"):
        st.session_state.chat_state = {"done": False}
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown("**Status:**")
    if st.session_state.chat_state.get("done"):
        st.success("Medical history collected.")
    else:
        st.info("Chat in progress.")


#   Chat history display  
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])


#   User input  
user_prompt = st.chat_input("Type your question or symptoms here...")

if user_prompt:
    # Display user message
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    st.chat_message("user").markdown(user_prompt)

    # Run through workflow
    state = st.session_state.chat_state
    state["user_message"] = user_prompt

    app = st.session_state.graph_app
    result = app.invoke(state)
    st.session_state.chat_state = result

    bot_reply = result.get("response", "")
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    st.chat_message("assistant").markdown(bot_reply)

    # If history is done, show JSON summary nicely
    if result.get("done") and "history" in result:
        st.subheader("📄 Collected Medical History (JSON)")
        st.json(result["history"].to_json())
