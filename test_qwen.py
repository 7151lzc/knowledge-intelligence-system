import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatTongyi

load_dotenv()

print("KEY =", os.getenv("DASHSCOPE_API_KEY"))

llm = ChatTongyi(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen-turbo"
)

resp = llm.invoke("你好")

print(resp.content)