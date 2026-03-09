```markdown
# AI Resume RAG Recruiter Assistant

An AI-powered Resume Question Answering system that allows recruiters to upload candidate resumes and ask intelligent questions about them using Retrieval-Augmented Generation (RAG).

The system processes resume documents, converts them into embeddings, stores them in a vector database, and uses a Large Language Model to generate accurate answers based on the resume content.

---

# Project Overview

Recruiters often need to manually read resumes to find relevant information about candidates. This project automates that process by enabling recruiters to upload a resume and ask natural language questions such as:

- What skills does the candidate have?
- What projects has the candidate worked on?
- What is the candidate’s educational background?

The system retrieves relevant sections from the resume and uses an LLM to generate context-aware answers.

---

# Features

- Resume upload (PDF format)
- AI-powered question answering on resumes
- Retrieval-Augmented Generation (RAG)
- Vector similarity search using FAISS
- Secure recruiter authentication using JWT
- Backend API built with FastAPI
- Interactive UI built with Streamlit
- Local LLM inference using Ollama (Llama3)
- Password hashing using bcrypt
- SQL database for recruiter management

---

# System Architecture

Frontend (Streamlit UI)

↓

FastAPI Backend

↓

LangChain RAG Pipeline

↓

FAISS Vector Database

↓

Local LLM (Llama3 via Ollama)

---

# Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- MySQL
- JWT Authentication
- Passlib (bcrypt)

### AI / RAG Stack
- LangChain
- FAISS Vector Store
- HuggingFace Embeddings
- Ollama (Llama3)
- PyPDFLoader

### Frontend
- Streamlit

### Database
- MySQL

---

# Project Structure

```

resume-rag-recruiter-ai
│
├── backend
│   ├── main.py
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── rag_pipeline.py
│
├── frontend
│   └── streamlit_app.py
│
├── data
│   └── resume.pdf
│
├── requirements.txt
├── README.md
└── .gitignore

```

---

# How the System Works

### Step 1: Resume Upload
The recruiter uploads a PDF resume through the Streamlit interface.

### Step 2: Document Processing
The resume is loaded and split into smaller chunks using LangChain's text splitter.

### Step 3: Embedding Generation
Each chunk is converted into vector embeddings using a HuggingFace embedding model.

### Step 4: Vector Storage
The embeddings are stored in a FAISS vector database for fast retrieval.

### Step 5: Question Answering
When a recruiter asks a question, the system retrieves the most relevant chunks from the resume and sends them to the LLM.

### Step 6: AI Response
The LLM generates an answer based on the retrieved context.

---

# Installation Guide

## 1. Clone the Repository

```

git clone [https://github.com/YOUR_USERNAME/resume-rag-recruiter-ai.git](https://github.com/YOUR_USERNAME/resume-rag-recruiter-ai.git)
cd resume-rag-recruiter-ai

```

---

# 2. Create Virtual Environment

```

python -m venv venv

```

Activate environment

Mac / Linux

```

source venv/bin/activate

```

Windows

```

venv\Scripts\activate

```

---

# 3. Install Dependencies

```

pip install -r requirements.txt

```

---

# 4. Setup Database

Create a MySQL database:

```

CREATE DATABASE GenAI;

```

Update database credentials in:

```

backend/database.py

```

Example:

```

USERNAME = "root"
PASSWORD = "yourpassword"
HOST = "localhost"
PORT = "3306"
DATABASE = "GenAI"

```

---

# 5. Install and Run Ollama

Download Ollama:

https://ollama.com

Run the LLM:

```

ollama run llama3

```

---

# 6. Start the FastAPI Server

```

uvicorn backend.main:app --reload

```

Server runs at:

```

[http://127.0.0.1:8000](http://127.0.0.1:8000)

```

You can view API docs at:

```

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

```

---

# 7. Run the Streamlit Frontend

```

streamlit run frontend/streamlit_app.py

```

---

# Usage

1. Register a recruiter account
2. Login using credentials
3. Upload a candidate resume
4. Ask questions about the resume

Example questions:

```

What programming languages does the candidate know?
What projects has the candidate completed?
What is the candidate’s education?
What tools does the candidate use?

```

The AI assistant will return answers extracted from the resume.

---

# Example Workflow

Upload Resume → Generate Embeddings → Store in FAISS → Ask Question → Retrieve Context → LLM Generates Answer

---

# Security Features

- JWT based authentication
- Password hashing using bcrypt
- Protected API endpoints
- Secure user validation

---

# Future Improvements

- Support multiple resumes
- Resume ranking system for recruiters
- Chat history storage
- Cloud deployment (AWS/GCP)
- PostgreSQL + pgvector
- Docker containerization
- Multi-user vector databases

---

# Author

Manish Kumar  
BTech Computer Science (AI & ML)

Aspiring Data Scientist | AI Engineer | GenAI Developer

---

# License

This project is open-source and available under the MIT License.
```

---
