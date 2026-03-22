from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    
    llm = Ollama(model="tinyllama")

    template = """
    You are an AI teacher.

    Explain the following topic in simple terms.

    Topic: {topic}
    """

    prompt_template = PromptTemplate(
        input_variables=["topic"],
        template=template
    )

    parser = StrOutputParser()

    # create chian 
    chain = prompt_template | llm | parser 

    result = chain.invoke({"topic": "AI Agents"})

    print("\nGenerate output\n")
    print(result)


if __name__ == "__main__":
    main()