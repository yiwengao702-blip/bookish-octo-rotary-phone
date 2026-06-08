import os
from typing import List

from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="deepseek-ai/DeepSeek-V4-Flash",
    temperature=0.0,
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
)


class CalendarEvent(BaseModel):
    name: str
    date: str
    participants : list[str]

structured_llm = llm.with_structured_output(schema=CalendarEvent)

result = structured_llm.invoke("Alice and Bob are going to a science fair on Friday.")
print(result)
print(type(result))
