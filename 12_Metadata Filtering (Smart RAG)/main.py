import os
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter


FILTER_MAP = {
    "wwe": "wwe",
    "game": "games",
    "python": "python",
    "ai": "python"
}

def load_all_documents(folder_path):

    documents = []

    for file in os.listdir(folder_path):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(folder_path, file), encoding="utf-8")
            docs  = loader.load()

            for doc in docs:
                doc.metadata["source"] = file.replace(".txt", "")
            
            documents.extend(docs)
    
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


def get_filter(query):
    query = query.lower()
    for key, value in FILTER_MAP.items():
        if key in query:
            return {"source": value}
    return None
    

def generate_response(query, llm, db):

    filter_condition = get_filter(query)

    if filter_condition:
        retriever = db.as_retriever(search_kwargs={"k": 2, "filter": filter_condition})
    else:
        retriever = db.as_retriever(search_kwargs={"k": 2})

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

    llm = OllamaLLM(model="phi3")

    print("Ask questions from your data (type 'exit' to quit)\n")

    while True:

        query = input("you: ")

        if query.lower() == "exit":
            break

        generate_response(query=query, llm=llm, db=db)


if __name__ == "__main__":
    main()
