from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import initialize_agent, Tool
from langchain.agents.agent_types import AgentType

def calculation_tool(input_text: str) -> str:
    try:
        return str(eval(input_text))
    except:
        return "Error in calculation"
    

def listTools():
     tools = [
         Tool(
             name = "Calculator",
             func = calculation_tool,
             description = "useful for solving math problems"
         )
     ]

     return tools


def listAgents(tools, llm):
    agent = initialize_agent(
        tools,
        llm,
        agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose = True
    )
    
    return agent
    

def main():
    llm = Ollama(model="tinyllama")
    
    tools = listTools()
    
    agent = listAgents(tools=tools, llm=llm)

    user_input = input("Ask something: ")

    result = agent.run(user_input)

    print("\nFinal Answer:\n")
    print(result)


if __name__ == "__main__":
    main()