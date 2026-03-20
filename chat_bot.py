from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate

def resposta_bot(mensagens, modelo):
    chat = ChatGroq(model=modelo)

    template = ChatPromptTemplate.from_messages(mensagens)
    chain = template | chat

    return chain.invoke({}).content