from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():

    llm = Ollama(model="tinyllama")
    parser = StrOutputParser()

    # Explanation Chain
    explain_prompt = PromptTemplate(
        input_variables=["input"],
        template="Explain the following in simple terms: {input}"
    )
    explain_chain = explain_prompt | llm | parser

    # Coding Chain
    code_prompt = PromptTemplate(
        input_variables=["input"],
        template="Write a Python code for: {input}"
    )
    code_chain = code_prompt | llm | parser

    # User input
    user_input = input("Ask something: ")

    # Simple routing logic
    if "code" in user_input.lower() or "python" in user_input.lower():
        result = code_chain.invoke({"input": user_input})
    else:
        result = explain_chain.invoke({"input": user_input})

    print("\nResponse:\n")
    print(result)


if __name__ == "__main__":
    main()