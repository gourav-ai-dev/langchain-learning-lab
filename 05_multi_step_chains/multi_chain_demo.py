from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    llm =  Ollama(model="tinyllama")

    # Step 1 Prompt (Explain)
    explain_template = """
    You are an AI teacher.

    Explain the following topic in simple terms.

    Topic: {topic}

    """

    explain_prompt  = PromptTemplate(
        input_variables=["topic"],
        template=explain_template
    )

    # Step 2 Prompt (Summarize)
    summarize_template = """
    Summarize the following explanation in 3 short bullet points.

    Explanation:
    {explanation}
    """

    summarize_prompt = PromptTemplate(
        input_variables=["explanation"],
        template=summarize_template
    )

    parser  =  StrOutputParser()
    
    # chain
    explain_chain  =  explain_prompt | llm | parser

    summarize_chain =  summarize_prompt | llm | parser

    # execution explain chian 

    explanation = explain_chain.invoke({"topic":"Explain Agents"})

    print("\nGenerated response\n")
    print(explanation)

    summarize = summarize_chain.invoke({"explanation": explanation })

    print("\nGenerated response\n")
    print(summarize)


if __name__ == "__main__":
    main()