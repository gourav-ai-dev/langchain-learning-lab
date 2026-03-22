def generate_answer(query, vectorstore, llm, memory):

    # Step 1: Retrieve relevant docs Top-K (Low K means less info high means too much noise)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    # Step 2: Get chat history
    chat_history = memory.get_history()

    # Step 3: Create prompt
    prompt = f"""
    You are an intelligent AI assistant.

    Use ONLY the provided context and chat history to answer.

    Rules:
    - If answer is not in context, say "I don't know"
    - Be clear and concise
    - Use chat history to understand follow-up questions

    Chat History:
    {chat_history}

    Context:
    {context}

    Question:
    {query}

    Answer:
    """
    # Step 4: LLM response
    response = llm.invoke(prompt)

    # Step 4: Save to memory
    memory.add(query, response)

    return response