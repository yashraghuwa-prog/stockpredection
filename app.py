import streamlit as st
from assistant import ask

st.title("Reliance Research Assistant")
st.caption("Experimental. Not investment advice.")

question = st.chat_input("Ask about Reliance")
if question:
    st.chat_message("user").write(question)
    with st.spinner("Thinking..."):
        answer = ask(question)          # TODO 1
    st.chat_message("assistant").write(answer)   # TODO 2
    