# Document Question Answering Chatbot using LangChain + ChromaDB

A simple Retrieval-Augmented Generation (RAG) chatbot built using:

- LangChain
- ChromaDB
- HuggingFace Embeddings
- Groq LLM
- Streamlit

This application allows users to:
- upload PDF documents
- ingest documents into a vector database
- perform semantic search
- ask natural language questions about uploaded documents

---

# Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Groq LLM
- Sentence Transformers

---

# Project Architecture

```text
PDF Document
      ↓
UnstructuredPDFLoader
      ↓
RecursiveCharacterTextSplitter
      ↓
Document Chunks
      ↓
HuggingFace Embeddings
      ↓
ChromaDB Vector Store
      ↓
Retriever
      ↓
RetrievalQA Chain
      ↓
Groq LLM
      ↓
Final Response
```

---

# Features

- PDF upload support
- Automatic document chunking
- Embedding generation
- Persistent ChromaDB storage
- Semantic similarity search
- Question-answering over custom documents
- Streamlit-based UI

---

# Folder Structure

```text
Document_QA_Chatbot/
│
├── chroma_db/
├── app.py
├── rag_utilities.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# Installation

## 1. Create Virtual Environment

```bash
python3 -m venv .venv
```

Activate environment:

### Mac/Linux

```bash
source .venv/bin/activate
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Required Packages

```text
streamlit
langchain
langchain-community
langchain-text-splitters
langchain-huggingface
langchain-groq
chromadb
langchain-chroma
sentence-transformers
unstructured
unstructured[pdf]
```

---

# Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

---

# Running the Application

```bash
streamlit run app.py
```

---

# Document Ingestion Flow

```text
Upload PDF
    ↓
Load PDF using UnstructuredPDFLoader
    ↓
Split into chunks
    ↓
Generate embeddings
    ↓
Store embeddings + text in ChromaDB
```

---

# Retrieval Flow

```text
User Question
    ↓
Convert question to embedding
    ↓
Similarity search in ChromaDB
    ↓
Retrieve relevant document chunks
    ↓
Construct prompt
    ↓
Generate answer using LLM
```

---

# Important Concepts Learned

## ChromaDB

Stores:
- embeddings/vectors
- original chunk text
- metadata
- document references

Used for semantic similarity search.

---

## Retriever

Responsible for:
- converting user query into embeddings
- performing vector similarity search
- returning relevant document chunks

---

## RetrievalQA Chain

LangChain abstraction that combines:
- retriever
- prompt construction
- LLM response generation

into a single pipeline.

---

## RecursiveCharacterTextSplitter

Splits large documents into smaller overlapping chunks for better retrieval quality.

---

# Streamlit UI

The application includes:
- PDF uploader
- ingestion button
- question input
- answer display

---

# .gitignore

```gitignore
.venv/
chroma_db/
__pycache__/
*.pyc
.env
```

---

# Future Improvements

- Chat history memory
- Multi-document support
- Streaming responses
- Source citations
- Hybrid retrieval
- Metadata filtering
- Conversational RAG
- Deployment to cloud

---

# Learning Outcomes

This project helped understand:
- RAG architecture
- vector databases
- embeddings
- semantic search
- document chunking
- LangChain retrievers
- RetrievalQA chains
- Streamlit integration
- persistent vector storage
