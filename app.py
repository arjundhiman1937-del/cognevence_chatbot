"""Streamlit chat interface. Run: streamlit run app.py"""
import streamlit as st

from chatbot.engine import Chatbot

st.set_page_config(page_title="LearnHub Assistant", page_icon="💬")


@st.cache_resource
def get_bot() -> Chatbot:
    return Chatbot()


st.title("LearnHub Assistant")
st.caption("Demo chatbot for a fictional institute: courses, fees, admission and more.")

with st.sidebar:
    st.header("Try asking")
    examples = ["What courses do you offer?", "How much is the ML course?",
                "Do you have weekend batches?", "Can I get a refund?"]
    clicked = next((q for q in examples if st.button(q, width="stretch")), None)
    debug = st.toggle("Show intent and confidence", value=True)
    if st.button("Clear chat"):
        st.session_state.history = []

history = st.session_state.setdefault("history", [])
prompt = st.chat_input("Type your question") or clicked
if prompt:
    reply = get_bot().reply(prompt)
    history.append(("user", prompt, None))
    history.append(("assistant", reply.text, f"intent: {reply.intent} | confidence: {reply.confidence:.2f}"))

for role, text, meta in history:
    with st.chat_message(role):
        st.write(text)
        if meta and debug:
            st.caption(meta)
