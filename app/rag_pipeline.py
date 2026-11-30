import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from app.document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)

from app.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)

# Load environment variables
load_dotenv()


# Initialize Gemini Model
def get_gemini_model():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found!")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key
    )

    return llm


# Process PDF and Create Vector Database
def process_document(pdf_file):

    text = extract_text_from_pdf(pdf_file)

    if not text.strip():
        raise ValueError("No text found in PDF!")

    chunks = split_text_into_chunks(text)

    vector_store = create_vector_store(chunks)

    save_vector_store(vector_store)

    return len(chunks)


# Generate Answer Using RAG
def ask_question(question):

    vector_store = load_vector_store()

    relevant_docs = vector_store.similarity_search(
        question,
        k=3
    )

    context = "\n\n".join(
        [doc.page_content for doc in relevant_docs]
    )

    prompt = ChatPromptTemplate.from_template(
        """
        Answer the question using the following context.

        If the answer is not available in the context,
        clearly say that the information is not available
        in the uploaded document.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    llm = get_gemini_model()

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.text


# Standalone Gemini Answer Generation
def generate_answer(question):

    llm = get_gemini_model()

    response = llm.invoke(question)

    return response.text