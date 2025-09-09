from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4.1-nano"


llm = ChatOpenAI(api_key=OPENAI_API_KEY, model_name=OPENAI_MODEL)

prompt = ChatPromptTemplate(messages=[
    ("system", "You are a helpful personal assistant."),
    ("human", "{user_input}")
])

def simple_chat(user_input):
    chain = prompt | llm
    response1 = chain.invoke({"user_input": user_input})
    return response1

if __name__ == "__main__":
    response1 = simple_chat("I want to learn AI")
    print("AI:", response1)

    response2 = simple_chat("Can you give me a learning plan?")
    print("AI:", response2)
