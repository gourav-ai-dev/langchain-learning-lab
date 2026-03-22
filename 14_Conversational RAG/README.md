# 🧠 Demo 14 — Conversational RAG (Chat with Your Documents)

## 📌 What is this?

This project implements a **Conversational Retrieval-Augmented Generation (RAG)** system.

Unlike basic RAG, this system:
- Understands **conversation history**
- Answers **follow-up questions**
- Maintains **context across multiple queries**

👉 It behaves like ChatGPT but on your **own data**

---

## ❓ Why this project?

Basic RAG systems fail when:
- User asks follow-up questions
- Context is missing from previous queries
- Conversation flow breaks

✅ This project solves that by combining:
- **Memory (chat history)**
- **Retrieval (FAISS vector search)**
- **LLM reasoning**

---

## 🎯 What problem does it solve?

Without Conversational RAG:
> User: What is LangChain?  
> User: Who created it?

❌ Basic RAG → "I don't know"

✅ Conversational RAG → Understands "it" = LangChain

---

## 🧱 Tech Stack

- **LLM**: Ollama (TinyLlama / Phi-3)
- **Framework**: LangChain
- **Vector DB**: FAISS
- **Embeddings**: Ollama Embeddings
- **Language**: Python

---

## ⚙️ Key Concepts Used

- Retrieval-Augmented Generation (RAG)
- Chat History / Memory
- Context Injection
- Document Chunking
- Vector Similarity Search

---

## 🔄 How it works (Flow)

1. Load documents
2. Split into chunks
3. Convert to embeddings
4. Store in FAISS vector DB
5. User asks a question
6. System:
   - Retrieves relevant chunks
   - Adds chat history
   - Sends to LLM
7. LLM generates context-aware response

---

## 🧪 Features

✅ Chat with documents  
✅ Context-aware responses  
✅ Follow-up question handling  
✅ Multi-turn conversation  
✅ Local LLM (no API cost)

---

## 📂 Project Structure


---

## 💻 What is implemented in code?

### 1. Document Loading
- Load text files from folder

### 2. Chunking
- RecursiveCharacterTextSplitter used
- Optimized chunk size & overlap

### 3. Embeddings
- Convert text → vectors

### 4. Vector Store
- FAISS used for similarity search

### 5. Conversational Chain
- Combines:
  - Retriever
  - LLM
  - Memory

### 6. Memory Handling
- Stores previous chat history
- Injects into prompt

---

## 🚀 How to run

```bash
pip install langchain langchain-community faiss-cpu ollama


conversational-rag/
│── main.py # Entry point (chat loop)
│── config.py # LLM configuration
│── loader.py # Load documents
│── text_splitter.py # Chunking logic
│── embeddings.py # Embedding model
│── vector_store.py # FAISS vector DB
│── rag_pipeline.py # Core RAG logic
│── memory.py # Chat memory
│── data/
│ └── sample.txt
│── README.md



---

## 🔄 System Flow

1. Load documents from `data/`
2. Split documents into chunks
3. Convert chunks into embeddings
4. Store embeddings in FAISS vector database
5. User asks a question
6. System:
   - Retrieves relevant chunks
   - Fetches chat history
   - Combines both into prompt
7. LLM generates response
8. Response is stored in memory

---

## 🧠 How It Works (Detailed)

### 1. Document Loading
- Uses `TextLoader` to read files

### 2. Chunking
- Uses `RecursiveCharacterTextSplitter`
- Improves retrieval accuracy

### 3. Embeddings
- Converts text into vectors
- Enables semantic similarity search

### 4. Vector Store (FAISS)
- Stores vectors for fast retrieval

### 5. Retrieval
- Top-K similar chunks are selected

### 6. Memory
- Stores previous conversation
- Injected into prompt for context awareness

### 7. Prompt Engineering
- Combines:
  - Chat history
  - Retrieved context
  - User query

---

## 💻 Features

✅ Chat with your documents  
✅ Context-aware follow-up questions  
✅ Multi-turn conversation  
✅ Local LLM (no API cost)  
✅ Modular and scalable architecture  

---

## 🚀 Setup Instructions

### 1. Install dependencies

```bash
pip install langchain langchain-community langchain-ollama faiss-cpu langchain-text-splitters

            ┌──────────────┐
            │  User Input  │
            └──────┬───────┘
                   ↓
        ┌────────────────────┐
        │  Vector Retriever  │
        └────────┬───────────┘
                 ↓
        ┌────────────────────┐
        │  Relevant Chunks   │
        └────────┬───────────┘
                 ↓
        ┌────────────────────┐
        │   Chat Memory      │
        └────────┬───────────┘
                 ↓
        ┌────────────────────┐
        │   Prompt Builder   │
        └────────┬───────────┘
                 ↓
        ┌────────────────────┐
        │       LLM          │
        └────────┬───────────┘
                 ↓
            ┌──────────────┐
            │   Response   │
            └──────────────┘