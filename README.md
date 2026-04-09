# 📄 RAG Document Chatbot

An AI-powered chatbot that lets you upload any PDF or text file and ask questions about it — powered by LangChain, FAISS, Groq LLM, FastAPI, and Streamlit.

## 🚀 Demo

> Upload a PDF → Ask questions → Get accurate answers with context from your document

## 🏗️ Architecture

User Question
│
▼
[Streamlit UI] ──POST /ask──► [FastAPI Backend]
│
┌────────────┴────────────┐
▼                         ▼
[FAISS Vector Store]        [Groq LLM API]
(find top 3 chunks)    (generate final answer)
└────────────┬────────────┘
▼
Answer + Sources
## 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| LLM | Groq API (llama-3.3-70b-versatile) |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector Store | FAISS |
| Orchestration | LangChain |
| Backend | FastAPI |
| Frontend | Streamlit |

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/rag-document-chatbot.git
cd rag-document-chatbot
```

### 2. Create virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install langchain-core langchain-groq langchain-community
pip install langchain-text-splitters langchain-huggingface
pip install fastapi uvicorn python-multipart
pip install faiss-cpu sentence-transformers
pip install streamlit requests pypdf
```

### 4. Set up environment variables
Create a `.env` file in the root directory:

GROQ_API_KEY=your_groq_api_key_here
Get your free Groq API key at [console.groq.com](https://console.groq.com)

### 5. Run the backend
```bash
cd backend
uvicorn main:app --reload
```

### 6. Run the frontend (new terminal)
```bash
cd frontend
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 💡 How It Works

1. **Upload** — User uploads a PDF or text file
2. **Chunk** — Document is split into 500-character overlapping chunks
3. **Embed** — Each chunk is converted to a vector using sentence-transformers
4. **Store** — Vectors are stored in FAISS for fast similarity search
5. **Query** — User's question is embedded and matched against stored chunks
6. **Answer** — Top 3 relevant chunks + question are sent to Groq LLM for a final answer

## 🔮 Future Improvements

- [ ] Support multiple documents simultaneously
- [ ] Add chat history for follow-up questions
- [ ] Show source page numbers in answers
- [ ] Deploy to Hugging Face Spaces
- [ ] Add support for web URLs as input

## 👤 Author

**Harish Choudhary**  
B.Tech CSE (AI) 