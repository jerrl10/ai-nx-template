"""Common LangChain chains and utilities."""

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import StrOutputParser

def create_basic_chain():
    """Create a basic LangChain chain."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant."),
        ("user", "{input}")
    ])

    model = ChatOpenAI(model="gpt-4", temperature=0.7)

    chain = prompt | model | StrOutputParser()

    return chain

def create_rag_chain():
    """Create a RAG chain for document Q&A."""
    # This is a placeholder - implement based on your vector store
    pass
