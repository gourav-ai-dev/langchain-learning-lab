# 12 - Multi Document RAG

## Goal
Build RAG system using multiple documents.

## Key Concept
Instead of a single file, we load multiple documents into one knowledge base.

## Steps

1. Load all documents from folder
2. Split into chunks
3. Convert to embeddings
4. Store in FAISS
5. Retrieve relevant chunks
6. Generate answer using LLM

## Benefits

- Handles large data
- Supports multiple topics
- More realistic AI system

## Learning

- RAG works on any number of documents
- Retrieval finds most relevant content across files

## Next Step

- Add metadata filtering
- Improve retrieval quality
- Move to LangGraph