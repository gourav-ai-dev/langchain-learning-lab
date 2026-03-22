from langchain_community.vectorstores import FAISS

def create_vector_store(chunks, embeddings):
    vectorstore = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )
    return vectorstore


# What is vectorstore? -> It’s an object that contains:
#                              - FAISS index (vectors)
#                              - Original documents
#                              - Search methods


# What’s happening during search ?

# Internally:
# Query → embedding vector
# Compare with all stored vectors
# Find closest ones (mathematically)
# Return top matches