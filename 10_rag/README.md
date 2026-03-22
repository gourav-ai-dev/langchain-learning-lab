# 11 - RAG (Retrieval Augmented Generation)

## What is RAG?

RAG is a technique where we combine:
- Retrieval (search relevant data)
- Generation (LLM generates answer)

Instead of relying only on LLM knowledge, we provide external data.

---

## Why RAG?

LLMs:
- Can hallucinate ❌
- Do not know private data ❌

RAG:
- Uses real data ✅
- Gives accurate answers ✅

---

## Core Concepts to Understand

### 1. Embeddings
- Convert text into numerical vectors
- Used for similarity comparison

Example:
"AI agent" → [0.12, 0.98, ...]

---

### 2. Vector Database
- Stores embeddings
- Finds similar data using vector similarity

Example:
FAISS

---

### 3. Retrieval
- Search relevant documents based on query

---

### 4. Augmentation
- Add retrieved data to prompt

---

### 5. Generation
- LLM generates final answer using context

---

## Architecture

User Query
      ↓
Embedding
      ↓
Vector Search (FAISS)
      ↓
Relevant Documents
      ↓
LLM
      ↓
Answer

---

## Key Learning

- LLM does not know everything
- We can provide external knowledge
- RAG makes AI systems accurate and useful

---

## Real World Use Cases

- Chat with PDFs
- Company knowledge bots
- AI assistants with custom data
- Resume analyzers

---

## Important Note

RAG quality depends on:
- Good embeddings
- Good chunking
- Good retrieval

---

## Next Step

Improve RAG using:
- Chunking strategies
- Better embeddings
- Advanced retrievers


# required packages - 1)  pip install -U langchain-ollama 2) pip install faiss-cpu alternative pip install chromadb

# If document is big → bad retrieval
# If query is specific → model struggles
# Accuracy drops


## Chunking

Chunking splits large documents into smaller pieces before embedding.

### Why needed?
- Improves retrieval accuracy
- Helps find exact information
- Reduces noise in results

### Key Parameters

- chunk_size: size of each chunk
- chunk_overlap: overlap between chunks

### Result

Better context → Better answers