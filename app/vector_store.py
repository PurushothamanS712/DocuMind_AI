from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def get_embedding_model():
    """
    Load HuggingFace embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


def create_vector_store(chunks):
    """
    Create FAISS vector database from text chunks.
    """

    embeddings = get_embedding_model()

    vector_store = FAISS.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    return vector_store


def save_vector_store(vector_store, path="faiss_index"):
    """
    Save FAISS database locally.
    """

    vector_store.save_local(path)


def load_vector_store(path="faiss_index"):
    """
    Load existing FAISS database.
    """

    embeddings = get_embedding_model()

    vector_store = FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store