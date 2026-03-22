from langchain_community.llms import Ollama

def main():
    llm= Ollama(model="tinyllama")
    
    # 1 Normal Prompt
    prompt1 = "Explain what an AI agent is."

    # 2 Role Prompt
    prompt2 = "You are a senior AI engineer. Explain what an AI agent is in simple terms."

    # 3 Structured Prompt
    prompt3 = """
    Explain what an AI agent is.

    Give the answer in this format:

    Definition:
    Example:
    """

    print("\n--- Normal Prompt ---\n")
    print(llm.invoke(prompt1))

    print("\n--- Role Prompt ---\n")
    print(llm.invoke(prompt2))

    print("\n--- Structured Prompt ---\n")
    print(llm.invoke(prompt3))


if __name__ == "__main__":
    main()