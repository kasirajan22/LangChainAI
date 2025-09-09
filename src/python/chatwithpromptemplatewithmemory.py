from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4.1-nano"


llm = ChatOpenAI(api_key=OPENAI_API_KEY, model_name=OPENAI_MODEL)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful personal assistant."),
    ("placeholder", "{chat_history}"),
    ("human", "{user_input}")
])

chain_with_memory = prompt | llm
store = {}

def get_history(session_id:str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

if __name__ == "__main__":

    chain_with_memory = RunnableWithMessageHistory(
        runnable = chain_with_memory,
        get_session_history = get_history,
        input_message_key = "user_input",
        history_message_key = "chat_history"
    )
    response1 = chain_with_memory.invoke(
        {"user_input":"I want to learn AI"}, 
        config={"configurable": {"session_id": "user1"}}
    )
    print("AI:", response1.content)
    print()
    response2 = chain_with_memory.invoke(
        {"user_input":"Can you give me a learning plan?"}, 
        config={"configurable": {"session_id": "user1"}}
    )
    print("AI:", response2.content)
    print()
    response3 = chain_with_memory.invoke(
        {"user_input":"Can you give me a learning plan?"}, 
        config={"configurable": {"session_id": "user2"}}
    )
    print("AI:", response3.content)