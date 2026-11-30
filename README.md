# 📚 DocuMind AI

### AI-Powered RAG Document Chatbot

DocuMind AI is an AI-powered Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on their content.

## 🚀 Features

- PDF Document Upload
- PDF Text Extraction
- Intelligent Text Chunking
- HuggingFace Embeddings
- FAISS Vector Database
- Semantic Similarity Search
- Google Gemini AI Integration
- Context-Based Question Answering
- Out-of-Context Question Handling
- Interactive Streamlit Interface

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Google Gemini AI
- HuggingFace
- FAISS
- Sentence Transformers
- PyPDF

## 🧠 Models

- **LLM:** Gemini 3.5 Flash Lite
- **Embedding Model:** all-MiniLM-L6-v2
- **Vector Database:** FAISS

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DocuMind_AI
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 6. Run Application

```bash
python -m streamlit run app/main.py
```

## 🏗️ RAG Architecture

1. Upload a PDF document.
2. Extract text using PyPDF.
3. Split extracted text into smaller chunks.
4. Generate embeddings using HuggingFace.
5. Store embeddings in FAISS Vector Database.
6. Retrieve relevant chunks using semantic similarity search.
7. Send retrieved context to Gemini AI.
8. Generate answers based on the uploaded document.

## 🧪 Testing

The application was tested with the following scenarios:

- **Test 1:** Ask a question related to the uploaded PDF.
- **Test 2:** Ask a question requiring information from the document.
- **Test 3:** Ask an unrelated question and verify that the chatbot responds that the information is unavailable in the uploaded document.

All three test scenarios passed.

## 🔮 Future Improvements

- Chat History
- Multiple PDF Support
- Document Summarization
- Improved Retrieval Accuracy
- Enhanced User Interface

## 👨‍💻 Author

Machine Learning & Generative AI Portfolio Project.
