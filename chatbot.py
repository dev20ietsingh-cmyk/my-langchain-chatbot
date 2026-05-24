# chatbot.py
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from config import get_llm


class Chatbot:
    def __init__(self):
        self.llm = get_llm()
        self.history = []

        self.prompt = ChatPromptTemplate.from_messages([
            ("system",
             "You are a friendly and helpful AI assistant. "
             "You remember everything said earlier in the conversation."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])

    def chat(self, user_message: str) -> str:
        chain = self.prompt | self.llm

        response = chain.invoke({
            "history": self.history,
            "input": user_message
        })

        self.history.append(HumanMessage(content=user_message))
        self.history.append(AIMessage(content=response.content))

        return response.content

    def clear_memory(self):
        self.history = []