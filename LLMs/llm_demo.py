from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model_name="text-davinci-003", api_key=os.getenv("OPENAI_API_KEY"))

result= llm.invoke("What is the capital of India")

print(result)
