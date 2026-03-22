from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

def main():
    llm = Ollama(model="tinyllama")

    # create a prompt template 
    template = """

    You are a senior AI teacher.

    Explain the following topic in simple terms:

    Topic: {topic}

     """
    prompt_template = PromptTemplate(
        input_variables=["topic"],
        template = template
    )

    final_prompt = prompt_template.format(topic="AI Agents")

    response = llm.invoke(final_prompt)
    print("\nGenerated response\n")
    print(response)

if __name__ == "__main__":
    main()