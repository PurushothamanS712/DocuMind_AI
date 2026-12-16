import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
import streamlit as st
import io
import hashlib

from app.rag_pipeline import process_document, ask_question


# Page Configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)


# Application Header
st.title("📚 DocuMind AI")
st.subheader("AI-Powered RAG Document Chatbot")

st.write(
    "Upload your PDF document and ask questions. "
    "Gemini AI will answer using your document."
)

st.divider()


# Initialize Session State
if "document_processed" not in st.session_state:
    st.session_state.document_processed = False


# PDF Upload Section
st.header("📄 Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:

    file_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    if st.session_state.get("file_hash") != file_hash:
        st.session_state.document_processed = False

    if st.button("Process PDF"):

        with st.spinner("Processing PDF and creating FAISS database..."):

            try:
                chunks = process_document(
                    io.BytesIO(uploaded_file.getvalue())
                )

                st.session_state.document_processed = True
                st.session_state.file_hash = file_hash
                st.session_state.document_name = uploaded_file.name

                st.success("PDF processed successfully!")

                st.info(f"Total Chunks Created: {chunks}")

            except Exception as e:
                st.error(f"PDF Processing Error: {e}")


# Question Answering Section
if st.session_state.document_processed:

    st.divider()

    st.header("💬 Ask Questions")

    st.success(
        f"Active Document: {st.session_state.document_name}"
    )

    question = st.text_input(
        "Enter your question about the document:"
    )

    if st.button("Get Answer"):

        if question.strip():

            with st.spinner("Gemini AI is generating your answer..."):

                try:
                    answer = ask_question(question)

                    st.subheader("🤖 Gemini AI Answer")

                    st.write(answer)

                except Exception as e:
                    st.error(f"Answer Generation Error: {e}")

        else:
            st.warning("Please enter a question.")

else:

    st.info("Please upload and process a PDF document to start chatting.")


# Footer
st.divider()

st.caption("DocuMind AI | RAG-Based Document Chatbot")
