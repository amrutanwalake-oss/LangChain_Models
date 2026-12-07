from langchain import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()

ChatOpenAI = ChatOpenAI(model_name="gpt-3.5-turbo", api_key=os.getenv("OPENAI_API_KEY"),temperature=0.7 )    
chat = ChatOpenAI.invoke("What is the capital of India")
print(chat)
