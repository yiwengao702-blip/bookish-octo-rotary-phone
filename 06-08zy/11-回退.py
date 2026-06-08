import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import openai

load_dotenv()

prompt = ChatPromptTemplate.from_template("请用一句话夸奖一下：{target}")
parser = StrOutputParser()

primary_llm = ChatOpenAI(
    temperature=0.7,
    model="deepseek-ai/DeepSeek-V4-Flash",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY")
)

fallback_llm = ChatOpenAI(
    temperature=0.7,
    timeout=10,
    model="Pro/moonshotai/Kimi-K2.6",
    base_url=os.getenv("King_BASE_URL"),
    api_key=os.getenv("King_API_KEY")
)


primary_llm_with_retry = primary_llm.with_retry(
    stop_after_attempt=3,
    retry_if_exception_type=(openai.APIError, openai.APIConnectionError)
)

chain_with_fallback = prompt | primary_llm_with_retry.with_fallbacks([fallback_llm]) | parser

if __name__ == "__main__":
    try:
        result = chain_with_fallback.invoke({"target": "正在努力学习 LangChain 的开发者"})
        print("\n调用成功！")
        print(result)
    except Exception as e:
        print("\n主模型+备用模型全部失败：")
        print(e)