# 🔐 RAG RBAC Chatbot

A **Retrieval-Augmented Generation (RAG)** based chatbot with **Role-Based Access Control (RBAC)** that restricts document access based on user roles.
Built with **FastAPI**, **Streamlit**, **ChromaDB**, and **LLMs**.

---

## 🚀 Overview

This project implements a secure RAG pipeline where users can query organizational data, and responses are generated using an LLM **only from documents they are authorized to access**.

It combines:

* Semantic search (vector embeddings)
* Context-aware LLM responses
* Role-based document filtering (RBAC)

---

## ✨ Features

* 🔍 Semantic document retrieval using embeddings
* 🤖 LLM-powered question answering
* 🔐 Role-Based Access Control (RBAC) for secure data access
* ⚡ FastAPI backend for scalable APIs
* 🖥️ Streamlit UI for interactive chat
* 📂 Multi-department document handling (finance, HR, engineering, etc.)

---

## 🏗️ Project Structure

```
rag-rbac-chatbot/
│
├── backend/
│   ├── main.py              # FastAPI server
│   ├── rag.py               # RAG pipeline with RBAC
│   ├── vector_store.py      # Vector DB creation
│   ├── load_documents.py    # Document loading & chunking
│   └── rbac.py              # Role-based access logic
│
├── frontend/
│   └── app.py               # Streamlit UI
│
├── data/                    # Department-wise documents
├── vectorstore/             # Chroma DB (ignored in git)
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🔐 Role-Based Access Control (RBAC)

| Role        | Accessible Departments |
| ----------- | ---------------------- |
| finance     | finance                |
| marketing   | marketing              |
| hr          | hr                     |
| engineering | engineering            |
| employee    | general                |
| c_level     | all departments        |

RBAC is enforced **during vector search**, ensuring users only retrieve authorized documents.

---

## ⚙️ Tech Stack

* **Python**
* **FastAPI**
* **Streamlit**
* **LangChain**
* **ChromaDB**
* **HuggingFace Embeddings**
* **Groq (LLM - LLaMA 3.1)**

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone https://github.com/your-username/rag-rbac-chatbot.git
cd rag-rbac-chatbot
```

### 2. Create virtual environment

```
python -m venv .venv
source .venv/bin/activate     # Mac/Linux
.venv\Scripts\activate        # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Set environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 5. Create Vector Database

```
python backend/vector_store.py
```

---

### 6. Run FastAPI server

```
uvicorn backend.main:app --reload
```

---

### 7. Run Streamlit UI

```
streamlit run frontend/app.py
```

---

## 💬 API Endpoint

### POST `/chat`

**Request:**

```json
{
  "query": "What is the total revenue?",
  "role": "finance"
}
```

**Response:**

```json
{
  "query": "...",
  "role": "...",
  "answer": "...",
  "sources": ["file1", "file2"]
}
```

---

## 🧠 How It Works

1. Documents are loaded and split into chunks
2. Chunks are converted into embeddings
3. Stored in Chroma vector database
4. User query → similarity search
5. RBAC filter applied on metadata
6. Retrieved context → passed to LLM
7. LLM generates answer using only allowed data

---

## ⚠️ Security Note

* API keys are stored using environment variables
* `.env` is excluded via `.gitignore`
* Never commit sensitive credentials

---

## 🚧 Future Improvements

* Add authentication (JWT/OAuth)
* Deploy on cloud (AWS / Render / Streamlit Cloud)
* Improve UI/UX
* Add logging & monitoring
* Support more file formats (PDF, DOCX)

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

## 📄 License

This project is for educational and demonstration purposes.
