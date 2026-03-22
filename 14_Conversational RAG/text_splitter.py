from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)
    return chunks



# RecursiveCharacterTextSplitter is one of the smartest splitters in LangChain.

# 👉 It tries to split text:

# First by paragraphs
# Then by sentences
# Then by words
# Then by characters (last resort)

# That’s why it's called “recursive”


# chunk_size=200 -> Each chunk will have ~200 characters Not tokens, not words → characters
# chunk_overlap=50 -> Each chunk overlaps with the previous one by 50 characters

#   Why this matters ?

#   Without overlap:
#     - Chunk 1: "LangChain is a framework..."
#     - Chunk 2: "...for building LLM apps"
#       (You might lose context between chunks)

#    With overlap:
#     - Chunk 1: "LangChain is a framework..."
#     - Chunk 2: "framework... for building LLM apps"
#       (Context is preserved)