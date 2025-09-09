from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4.1-nano"


llm = ChatOpenAI(api_key=OPENAI_API_KEY, model_name=OPENAI_MODEL)


def simple_chat_without_memory(user_input):
    response = llm.invoke(user_input)
    return response.content

if __name__ == "__main__":
    response1 = simple_chat_without_memory("I want to learn AI")
    print("AI:", response1)

    response2 = simple_chat_without_memory("Can you give me a learning plan?")
    print("AI:", response2)
