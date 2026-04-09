import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("📄 RAG Document Chatbot")
st.caption("Upload a PDF and ask questions about it")

# Upload section
uploaded_file = st.file_uploader("Upload PDF or TXT", 
                                  type=["pdf", "txt"])
if uploaded_file:
    with st.spinner("Processing document..."):
        response = requests.post(
            f"{API_URL}/upload",
            files={"file": uploaded_file}
        )
    st.success(response.json()["message"])

# Chat section
st.divider()
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input
if question := st.chat_input("Ask a question about your document..."):
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    
    with st.spinner("Thinking..."):
        response = requests.post(
            f"{API_URL}/ask",
            json={"question": question}
        )
        answer = response.json().get("answer", "Error occurred")
    
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    st.rerun()