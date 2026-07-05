# RAG-Based Question Answering System

A Retrieval-Augmented Generation (RAG) based Question Answering system that retrieves relevant information from a knowledge base and generates accurate answers using a Large Language Model (LLM).

---

# Features

-  Document ingestion pipeline
-  Semantic search using vector embeddings
-  LLM-powered answer generation
-  Modular project structure
-  Configurable through a central config file
-  Easy to extend with new data sources and LLMs

---

## Project Structure

```
.
├── app
│   ├── generation
│   │   └── Generates final answers using the LLM
│   │
│   ├── ingestion
│   │   └── Loads documents, chunks text, and creates embeddings
│   │
│   ├── retrieval
│   │   └── Retrieves the most relevant documents from the vector database
│   │
│   ├── __init__.py
│   ├── config.py
│   └── main.py
│
├── requirements.txt
└── .gitignore
```

---

# Workflow

```
                 User Question
                       │
                       ▼
               Retriever Module
                       │
         Search Relevant Documents
                       │
                       ▼
             Retrieved Context
                       │
                       ▼
               LLM Generation
                       │
                       ▼
                 Final Answer
```

---

##  Architecture

```
                +----------------+
                | User Question  |
                +--------+-------+
                         |
                         v
                +----------------+
                |   Retrieval    |
                +--------+-------+
                         |
          Relevant Chunks/Documents
                         |
                         v
                +----------------+
                |   Generation   |
                +--------+-------+
                         |
                         v
                +----------------+
                | Final Response |
                +----------------+
```

---

##  Modules

 1. Ingestion

Responsible for preparing the knowledge base.

Tasks:

- Load documents
- Split documents into chunks
- Generate embeddings
- Store embeddings in a vector database

---

2. Retrieval

Responsible for finding the most relevant information.

Tasks:

- Convert user query into embedding
- Perform similarity search
- Retrieve Top-K relevant chunks

---

 3. Generation

Responsible for producing the final answer.

Tasks:

- Combine retrieved context
- Construct prompt
- Send prompt to LLM
- Return final answer

---

## RAG Pipeline

```
Documents
    │
    ▼
Ingestion
    │
Chunking
    │
Embeddings
    │
Vector Database
    │
──────────────
User Question
    │
Query Embedding
    │
Similarity Search
    │
Relevant Context
    │
LLM
    │
Answer
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd rag-qna
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run the Project

```bash
python app/main.py
```

---

# Requirements

- Python 3.10+
- Vector Database (FAISS / Chroma / Pinecone)
- Embedding Model
- Large Language Model (OpenAI/Gemini/Llama/etc.)

---

# Configuration

Update all project settings inside

```
app/config.py
```

Examples:

- API Keys
- Embedding Model
- LLM Model
- Vector Database
- Chunk Size
- Top-K Retrieval

---

# Advantages of RAG

- Reduces hallucinations
- Uses external knowledge
- Provides context-aware answers
- No need to retrain the LLM
- Easily updatable knowledge base

---

# Future Improvements

- PDF support
- DOCX support
- Metadata filtering
- Conversation memory
- Hybrid Search (BM25 + Vector Search)
- Streaming responses
- Multi-document QA
- Web interface using Streamlit/React

---

## 👨‍💻 Author

Built as a modular Retrieval-Augmented Generation (RAG) Question Answering system for efficient document retrieval and context-aware answer generation.
