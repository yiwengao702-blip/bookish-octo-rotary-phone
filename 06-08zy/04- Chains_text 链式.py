from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv

load_dotenv()

prompt = ChatPromptTemplate.from_template("请用{tone}风格回答：{question}")

model = init_chat_model(
    model="deepseek-ai/DeepSeek-V4-Flash",
    model_provider="openai",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    temperature=0.0
)

chain = prompt | model

result = chain.invoke({
    "tone": "幽默",
    "question": "什么是人工智能？"
})

print(result.content)
