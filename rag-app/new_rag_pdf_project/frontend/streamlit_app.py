
import streamlit as st
import requests

st.title("RAG PDF Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    files = {"file": uploaded_file.getvalue()}
    res = requests.post("http://localhost:8000/upload", files=files)
    st.success("PDF uploaded!")

query = st.text_input("Ask a question")

if st.button("Send"):
    res = requests.get("http://localhost:8000/chat", params={"query": query})
    st.write(res.json()["answer"])