from langchain_community.llms import Ollama
from langchain_community.memory import ConversationBufferMemory
from langchain_community.chains import ConversationChain


def main():

    llm = Ollama(model="tinyllama")

    # 🧠 Memory
    memory = ConversationBufferMemory()

    # Chain with memory
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )

    print("Start chatting (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        response = conversation.run(user_input)

        print("AI:", response)


if __name__ == "__main__":
    main()