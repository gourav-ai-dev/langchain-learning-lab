from langchain_ollama import OllamaEmbeddings

def get_embeddings():
    embeddings = OllamaEmbeddings( # similar to OllamaLLM, but instead of generating text:
                                   # It generates vector representations
        model="nomic-embed-text"
    )
    return embeddings