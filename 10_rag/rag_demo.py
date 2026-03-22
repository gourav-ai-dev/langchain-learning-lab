from langchain_ollama import OllamaLLM
from langchain_community.document_loaders import TextLoader
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

def loadDocs():
    loader =  TextLoader("data.txt")
    documents = loader.load()

    return documents

def embeddAndStore(documents):
    embeddings = OllamaEmbeddings(model="phi3")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    db = FAISS.from_documents(chunks, embeddings)

    return db


def promptAndPrint(context, query, llm):
    prompt = f"""
        Answer ONLY using the context below.

        Context:
        {context}

        Question:
        {query}
        """
    
    response = llm.invoke(prompt)

    print("\nAI:", response, "\n")


def userIntrection(retriever):
            
    llm = OllamaLLM(model="phi3")

    print("Ask questions from your data (type 'exit' to quit)\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit" :
            break

        docs =  retriever.invoke(query)

        context = "\n".join([doc.page_content for doc in docs])

        promptAndPrint(context=context, query=query, llm=llm)




def main():

    documents = loadDocs()
    
    db = embeddAndStore(documents)

    retriever = db.as_retriever()

    userIntrection(retriever=retriever)



if __name__ == "__main__":
    main()