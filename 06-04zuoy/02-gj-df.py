from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
# from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.messages import HumanMessage, AIMessage
from openai import conversations

load_dotenv()



llm = ChatOpenAI(


    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    model="deepseek-ai/DeepSeek-V4-Flash"
)

# response = llm.invoke("你好，介绍一下LangChain")
# print(response.content)


# response = llm.invoke([
#     SystemMessage(content="你是一个专业的Python编程助手"),
#     HumanMessage(content="什么是装饰器？")
# ])
# print(response.content)


# conversation = [
#     HumanMessage(content="什么是LangChain？"),
#     AIMessage(content="LangChain是一个用于开发大模型应用的框架。"),
#     HumanMessage(content="它有哪些核心组件？")
# ]
#
# response = llm.invoke(conversation)
# print(response.content)


# tuple_messages = [
#     ("system", "你是一个专业的Python编程助手"),
#     ("user", "什么是装饰器？")
# ]

# dict_messages = [
#     {"role": "system", "content": "你是一个专业的Python编程助手"},
#     {"role": "user", "content": "什么是装饰器？"}
# ]

# print(llm.invoke(tuple_messages))
# print(llm.invoke(dict_messages))



prompt_template = [
    {"role": "system", "content": "你是一个{role}"},
    {"role": "user",   "content": "请解释{topic}"}
]

messages = [
    {
        "role": t["role"],
        "content": t["content"].format(
            role="翻译助手",
            topic="机器翻译",
        ),
    }
    for t in prompt_template
]
print(llm.invoke(messages).content)