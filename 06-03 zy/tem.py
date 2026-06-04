# uv add openai python-dotenv
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),

)

model = "Qwen/Qwen2.5-7B-Instruct"
completion = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "将'你好'翻译成意大利语"}],
)
print(completion.choices[0].message.content)





