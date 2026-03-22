from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    llm = Ollama(model="tinyllama")

    ai_template = """
    Classify the following user input into one of these categories:
        - code
        - explanation

        Only return one word: code or explanation

        Input: {input}
    """

    ai_prompt = PromptTemplate(
        input_variables=['input'],
        template=ai_template
    )

    parser = StrOutputParser()

    ai_chain = ai_prompt | llm | parser

    explain_prompt = PromptTemplate(
        input_variables=["input"],
        template="Explain in simple terms: {input}"
    )
    explain_chain = explain_prompt | llm | parser

    code_prompt = PromptTemplate(
        input_variables=['input'],
        template="Write Python code for: {input}"
    )
    code_chain = code_prompt | llm | parser

    user_input = input("Ask something ")

    ai_output = ai_chain.invoke({"input":user_input}).strip().lower()

    print(f"ai output ----- {ai_output}")

    if "code" in ai_output.strip():
        code  = code_chain.invoke({"input":user_input})
        print("\ncode : \n")
        print(code)
    else:
        explain = explain_chain.invoke({"input": user_input})
        print("\nexplain : \n")
        print(explain)


if __name__ == "__main__":
    main()
