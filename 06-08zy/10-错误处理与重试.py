import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


prompt = ChatPromptTemplate.from_template("请用一句话夸奖一下：{target}")
parser = StrOutputParser()


llm = ChatOpenAI(
    temperature=0.7,
    timeout=0.001,
    model="deepseek-ai/DeepSeek-V4-Flash",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY")
)


llm_with_retry = llm.with_retry(
    stop_after_attempt=3
)


retry_chain = prompt | llm_with_retry | parser


if __name__ == "__main__":
    try:
        print("正在发起请求（后台会自动重试3次）...")
        result = retry_chain.invoke({"target": "正在努力学习 LangChain 的开发者"})
        print("\n[调用成功] 最终大模型回复：")
        print(result)

    except Exception as e:
        print("\n[最终失败] 重试3次后依然失败！错误原因：")
        print(e)