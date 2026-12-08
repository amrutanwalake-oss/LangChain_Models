
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
chat_history = [
    system_message := SystemMessage(content="You are a helpful assistant that provides information about research papers."),
]

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    print("Gemini:", result.text)   
    chat_history.append(AIMessage(content=result.text))