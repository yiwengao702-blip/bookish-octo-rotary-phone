from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os
from dotenv import load_dotenv

load_dotenv()

store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


prompt = ChatPromptTemplate.from_messages([
    ("system", "你是AI助手"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])


llm = ChatOpenAI(
    model="deepseek-ai/DeepSeek-V4-Flash",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    temperature=0.0
)


chain = prompt | llm

chain_with_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

response_1 = chain_with_history.invoke(
    {"input": "我叫希文"},
    config={"configurable": {"session_id": "user123"}}
)
print("第一轮回复：", response_1.content)

response_2 = chain_with_history.invoke(
    {"input": "我叫什么名字？"},
    config={"configurable": {"session_id": "user123"}}
)
print("第二轮回复：", response_2.content)