from langchain_ollama import ChatOllama

def get_llm():
    llm = ChatOllama(
        model="mistral",
        temperature =0    
    )
    return llm