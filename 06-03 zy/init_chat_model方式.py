from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()

# 阿里百炼
llm_bl = init_chat_model(
    model="qwen3.7-max",
    model_provider="openai",
    api_key=os.getenv("BL_API_KEY"),
    base_url=os.getenv("BL_BASE_URL")
)

# 硅基流动
llm_silicon = init_chat_model(
    model="deepseek-ai/DeepSeek-V4-Pro",
    model_provider="openai",
    api_key=os.getenv("DF_API_KEY"),
    base_url=os.getenv("DF_BASE_URL")
)

# 测试
print("百炼：", llm_bl.invoke("你好!你是哪家大模型").content)
print("硅基：", llm_silicon.invoke("你好!你是哪家大模型").content)