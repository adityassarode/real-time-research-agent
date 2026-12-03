import streamlit as st
from agent import ask_agent

st.title("Real-Time Research Agent")
st.caption("Ask questions and get real-time answers with sources.")


if "messages" not in st.session_state:
    st.session_state.messages = []

for role, msg in st.session_state.messages:
    st.chat_message(role).write(msg)

if question := st.chat_input("Ask anything..."):
    st.chat_message("user").write(question)
    st.session_state.messages.append(("user", question))
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ask_agent(question)
        st.write(response)

    st.session_state.messages.append(("assistant", response))
