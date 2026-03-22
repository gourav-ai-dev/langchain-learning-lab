from langchain_community.document_loaders import TextLoader

def load_documents():
    loader = TextLoader("data/sample.txt") #There are many loaders: PDFLoader,CSVLoader,WebBaseLoader,etc.
    documents = loader.load()
    return documents





# What is a Document?

# Each item in documents looks like:

# Document(
#     page_content="Actual text from file...",
#     metadata={"source": "data/sample.txt"}
# )

# 🔹 Two important parts:
# 1. page_content ->  The actual text
# 2. metadata -> Extra info (source, page number, etc.)