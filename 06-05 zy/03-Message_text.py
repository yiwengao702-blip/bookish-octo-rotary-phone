from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content="你是一个有帮助的AI助手"),
    HumanMessage(content="你好！"),
    AIMessage(content="你好！有什么可以帮助你的？"),
    ("human","请介绍{topic}")
])

messages = chat_prompt.invoke({"topic": "LangChain"})
print(messages)
