import os
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
# 新增：导入并行链工具（修复字典无invoke方法）
from langchain_core.runnables import RunnableParallel

# 加载环境变量
load_dotenv()

# 初始化 DeepSeek 模型
llm = ChatOpenAI(
    model="deepseek-ai/DeepSeek-V4-Flash",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    temperature=0.1
)

# ========================
# 1. 基础链（最简 LCEL）
# ========================
prompt = ChatPromptTemplate.from_template("用一句话介绍：{topic}")
base_chain = prompt | llm | StrOutputParser()


# ========================
# 2. 结构化输出（强制格式）
# ========================
class Result(BaseModel):
    answer: str  # 回答内容
    confidence: float  # 置信度 0-1


structured_llm = llm.with_structured_output(Result)
structured_chain = prompt | structured_llm

# ========================
# 3. 并行链（多任务同时执行）【核心修复】
# ========================
translate_prompt = ChatPromptTemplate.from_template("翻译成{lang}：{text}")
translate_chain_en = translate_prompt.partial(lang="英文") | llm | StrOutputParser()
translate_chain_kr = translate_prompt.partial(lang="韩文") | llm | StrOutputParser()

# 修复：用 RunnableParallel 包装字典，变成合法的 LCEL 并行链
parallel_chain = RunnableParallel({
    "en": translate_chain_en,
    "kr": translate_chain_kr
})

# ========================
# 4. 带对话历史的链（多轮记忆）
# ========================
store = {}


def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


history_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是AI助手"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])
chat_chain = history_prompt | llm | StrOutputParser()

chain_with_history = RunnableWithMessageHistory(
    chat_chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

# ========================
# 🧪 统一测试所有功能
# ========================
if __name__ == "__main__":
    print("=" * 50)
    print("1. 基础链结果：")
    print(base_chain.invoke({"topic": "AI"}))

    print("\n" + "=" * 50)
    print("2. 结构化输出结果：")
    res = structured_chain.invoke({"topic": "人工智能"})
    print(f"答案：{res.answer}\n置信度：{res.confidence}")

    print("\n" + "=" * 50)
    print("3. 并行翻译结果：")
    # 现在可以正常调用 invoke 了
    print(parallel_chain.invoke({"text": "我爱编程"}))

    print("\n" + "=" * 50)
    print("4. 对话历史测试：")
    print(chain_with_history.invoke(
        {"input": "我叫希文"},
        config={"configurable": {"session_id": "test123"}}
    ))
    print(chain_with_history.invoke(
        {"input": "我叫什么？"},
        config={"configurable": {"session_id": "test123"}}
    ))