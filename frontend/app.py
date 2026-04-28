import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="RAG RBAC Chatbot", layout="centered")

st.title("🤖 FinSolve AI Chatbot")
st.write("Secure AI assistant with Role-Based Access Control")

# Role selection
role = st.selectbox(
    "Select your role",
    ["employee", "finance", "marketing", "hr", "engineering", "c_level"]
)

# User input
query = st.text_input("Ask your question")

# Button
if st.button("Ask"):
    if query:
        with st.spinner("Thinking..."):
            response = requests.post(API_URL, json={
                "query": query,
                "role": role
            })

            if response.status_code == 200:
                data = response.json()

                st.subheader("💡 Answer")
                st.write(data["answer"])

                st.subheader("📄 Sources")
                for src in data["sources"]:
                    st.write(src)

            else:
                st.error("Something went wrong!")
    else:
        st.warning("Please enter a question")