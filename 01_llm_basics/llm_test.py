from langchain_community.llms import Ollama


def main():
    llama =  Ollama(model="tinyllama")
    response = llama.invoke("Explain me what is the use of agentic AI and will it achiece by langchain ?")
    print(response)


if __name__ == "__main__":
    main()