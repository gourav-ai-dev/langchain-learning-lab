import os
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_all_documents(folder_path):

    documents = []

    for file in os.listdir(folder_path):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(folder_path, file))
            documents.extend(loader.load())
    
    return documents

def create_vector_store(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 200,
        chunk_overlap= 50
    )

    chunks = splitter.split_documents(documents=documents)

    print(f"Total chunks created: {len(chunks)}")

    embeddings = OllamaEmbeddings(model="phi3")

    db = FAISS.from_documents(chunks, embedding=embeddings)

    return db

def generate_response(query, retriever, llm):

    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer ONLY using the context below.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    print("\nAI:", response, "\n")


def main():

    documents  = load_all_documents("./data")

    db = create_vector_store(documents=documents)

    retriever = db.as_retriever(search_kwargs={"k": 2})

    llm = OllamaLLM(model="phi3")

    print("Ask questions from your data (type 'exit' to quit)\n")

    while True:

        query = input("you: ")

        if query.lower() == "exit":
            break

        generate_response(query=query, retriever=retriever, llm=llm)


if __name__ == "__main__":
    main()
