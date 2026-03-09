# 🤖 AI Resume RAG Recruiter Assistant

> An AI-powered Resume Question Answering system for recruiters — upload a resume, ask questions, get instant answers.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?logo=fastapi)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit)](https://streamlit.io)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-yellow)](https://langchain.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

---

## 📌 Overview

Recruiters spend significant time manually reading through resumes to find relevant candidate information. This project automates that process using **Retrieval-Augmented Generation (RAG)** — enabling recruiters to upload a PDF resume and ask natural language questions like:

- *"What programming languages does the candidate know?"*
- *"What projects has the candidate worked on?"*
- *"What is the candidate's educational background?"*

The system retrieves the most relevant sections from the resume and uses a local LLM to generate accurate, context-aware answers.

---

## ✨ Features

- 📄 **Resume Upload** — supports PDF format
- 💬 **Natural Language Q&A** — ask anything about the resume
- 🔍 **RAG Pipeline** — retrieval-augmented generation for accurate answers
- ⚡ **FAISS Vector Search** — fast semantic similarity retrieval
- 🔐 **JWT Authentication** — secure recruiter login
- 🧠 **Local LLM** — runs fully offline using Ollama (Llama3)
- 🖥️ **Streamlit UI** — simple and interactive frontend
- 🛡️ **bcrypt Password Hashing** — secure credential storage

---

## 🏗️ System Architecture

```
Recruiter (Browser)
        │
        ▼
 Streamlit Frontend
        │
        ▼
  FastAPI Backend  ←──── JWT Auth
        │
        ▼
 LangChain RAG Pipeline
        │
   ┌────┴────┐
   ▼         ▼
FAISS     Ollama
Vector    (Llama3)
Store
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit |
| **Backend** | FastAPI, SQLAlchemy |
| **Database** | MySQL |
| **Auth** | JWT, Passlib (bcrypt) |
| **AI / RAG** | LangChain, FAISS, HuggingFace Embeddings |
| **LLM** | Ollama (Llama3) |
| **Document Parsing** | PyPDFLoader |

---

## 📁 Project Structure

```
resume-rag-recruiter-ai/
│
├── backend/
│   ├── main.py            # FastAPI app & routes
│   ├── auth.py            # JWT authentication
│   ├── database.py        # DB connection & config
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   └── rag_pipeline.py    # LangChain RAG logic
│
├── frontend/
│   └── streamlit_app.py   # Streamlit UI
│
├── data/
│   └── resume.pdf         # Sample resume (for testing)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ How It Works

```
Upload PDF  →  Split into Chunks  →  Generate Embeddings
                                              │
                                              ▼
                                      Store in FAISS
                                              │
                              Ask Question ───┘
                                              │
                                     Retrieve Top Chunks
                                              │
                                       Send to Llama3
                                              │
                                      Get AI Answer ✅
```

1. **Upload** — Recruiter uploads a PDF resume via the Streamlit UI
2. **Chunk** — Resume is split into smaller text chunks using LangChain's text splitter
3. **Embed** — Each chunk is converted into a vector embedding via HuggingFace
4. **Store** — Embeddings are saved to a FAISS vector store
5. **Query** — Recruiter asks a question; relevant chunks are retrieved
6. **Answer** — Llama3 generates a natural language answer from the context

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10+
- MySQL
- [Ollama](https://ollama.com) installed locally
- Node.js (optional, for any frontend tooling)

---

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-rag-recruiter-ai.git
cd resume-rag-recruiter-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Mac / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Create a MySQL database:

```sql
CREATE DATABASE GenAI;
```

Then update your credentials in `backend/database.py`:

```python
USERNAME = "root"
PASSWORD = "yourpassword"
HOST = "localhost"
PORT = "3306"
DATABASE = "GenAI"
```

### 5. Start Ollama + Pull Llama3

```bash
ollama run llama3
```

### 6. Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

- API runs at: `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`

### 7. Launch the Streamlit Frontend

```bash
streamlit run frontend/streamlit_app.py
```

---

## 💡 Usage

1. **Register** a recruiter account
2. **Login** with your credentials
3. **Upload** a candidate's PDF resume
4. **Ask questions** in natural language

**Example questions:**
```
What programming languages does the candidate know?
What projects has the candidate completed?
What is the candidate's educational background?
What tools and frameworks does the candidate use?
Does the candidate have any leadership experience?
```

---

## 🔐 Security

| Feature | Implementation |
|---|---|
| Authentication | JWT (JSON Web Tokens) |
| Password Storage | bcrypt hashing via Passlib |
| API Protection | Protected endpoints with token validation |
| User Validation | Secure login flow |

---

## 🗺️ Roadmap

- [ ] Support multiple resumes per session
- [ ] Resume ranking system for recruiters
- [ ] Chat history persistence
- [ ] PostgreSQL + pgvector migration
- [ ] Docker containerization
- [ ] Cloud deployment (AWS / GCP)
- [ ] Multi-user vector database support

---

## 👤 Author

**Manish Kumar**  
BTech Computer Science — AI & ML  
*Aspiring Data Scientist | AI Engineer | GenAI Developer*

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
