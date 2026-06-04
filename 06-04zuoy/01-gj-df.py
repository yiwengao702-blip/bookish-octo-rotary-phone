from langchain_core.messages import (
    HumanMessage,SystemMessage,AIMessage
)
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()


llm = ChatOpenAI(
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    model="deepseek-ai/DeepSeek-V4-Flash"
)


conversation = [
    SystemMessage(content="你是一个有帮助的AI助手"),
    HumanMessage(content="你好，我叫gyw"),
    AIMessage(content="你好！gyw,有什么我可以帮助你的吗？"),
    HumanMessage(content="我叫什么名字？"),
]

response = llm.invoke(conversation)
print(response.content)