from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load env variables
load_dotenv()

# Streamlit page setup
st.set_page_config(
    page_title="💬 Generative Chatbot",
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

# LLM initialization
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

# Chat input (ONLY ONCE)
user_prompt = st.chat_input("Ask Chatbot...", key="chat_input_main")

if user_prompt:
    # Save user message
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_prompt
    })

    # Show user message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # LLM response
    response = llm.invoke([
        {"role": "system", "content": "You are a helpful assistant"},
        *st.session_state.chat_history
    ])

    assistant_response = response.content

    # Save assistant message
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": assistant_response
    })

    # Show assistant message
    with st.chat_message("assistant"):
        st.markdown(assistant_response)

    st.rerun()
