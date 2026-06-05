import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

llm = ChatOpenAI(
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    model="deepseek-ai/DeepSeek-V4-Flash"
)

chat_history = [
    SystemMessage(content="你是专业的Python编程助手，回答简洁、通俗易懂，适合编程新手"),
    HumanMessage(content="Python中列表和元组有什么区别？"),
    AIMessage(content="列表可修改、用[]定义；元组不可修改、用()定义，元组更安全高效。"),
    HumanMessage(content="那Python怎么遍历字典？"),
    AIMessage(content="可以用for循环遍历键值对，items()方法能同时获取key和value。"),
    HumanMessage(content="总结一下这两个知识点的核心用法")
]

resp = llm.invoke(chat_history)

print('-----AI对话----')
print(resp.content)

usage_data = resp.usage_metadata
input_tokens = usage_data["input_tokens"]
output_tokens = usage_data["output_tokens"]
total_tokens = input_tokens + output_tokens

print('\n------Token合计------')
print(f'输入token:{input_tokens}')
print(f'输出token:{output_tokens}')
print(f'合计token:{total_tokens}')
