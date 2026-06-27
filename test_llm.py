from langchain_community.chat_models import ChatTongyi
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatTongyi(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen-turbo"
)

prompt = """
资料：

执行过程是在规划过程基础上开展数据治理工作。

评价过程是对数据治理执行情况进行评价。

改进过程是对数据治理执行情况进行分析和改进。

问题：

数据治理实施过程包括哪些阶段

回答：
"""

response = llm.invoke(prompt)

print(response.content)