from langchain_ollama import OllamaLLM

def get_llm():
    llm = OllamaLLM(
        model="tinyllama",  # you can switch to phi3 later
        temperature=0.7 # This controls randomness / creativity
    )
    return llm


# | Value | Behavior                               |
# | ----- | -------------------------------------- |
# | 0.0   | Deterministic (same output every time) |
# | 0.3   | Focused, factual                       |
# | 0.7   | Balanced (your current setting)        |
# | 1.0+  | Creative, more random                  |
