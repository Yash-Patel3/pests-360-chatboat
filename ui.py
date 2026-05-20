import streamlit as st
import requests

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")

st.title("🤖 RAG Chatbot Demo")

question = st.text_input("Ask a question from uploaded documents:")

if st.button("Ask"):
    if question.strip():
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"question": question}
        )

        if response.status_code == 200:
            data = response.json()

            st.subheader("Answer")
            st.write(data["answer"])

            if "sources" in data:
                st.subheader("Sources")
                st.json(data["sources"])
        else:
            st.error("API error")
    else:
        st.warning("Please enter a question")