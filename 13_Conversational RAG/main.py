from loader import load_documents
from text_splitter import split_documents
from embeddings import get_embeddings
from vector_store import create_vector_store
from config import get_llm
from rag_pipeline import generate_answer
from memory import ChatMemory

def main():
    # Load + split
    docs = load_documents()
    chunks = split_documents(docs)

    # Embeddings + Vector DB
    embeddings = get_embeddings()
    vectorstore = create_vector_store(chunks, embeddings)

    # LLM
    llm = get_llm()
    memory = ChatMemory()

    print("\n💬 Ask your questions (type 'exit' to quit)\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        answer = generate_answer(query, vectorstore, llm, memory)

        print("\n🤖 AI:")
        print(answer)
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()