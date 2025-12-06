from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("💬 Generative AI Chatbot")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Initialize LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

# User input
user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    # Show user message
    st.chat_message("user").markdown(user_prompt)

    # Add to session history
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    # Prepare messages for LLM
    messages = [
        {"role": "system", "content": "You are a helpful assistant"},
        *st.session_state.chat_history
    ]

    # LLM response
    response = llm.invoke(messages)
    assistant_response = response.content

    # Add assistant message to chat history
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistant_response}
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
