import os
from dotenv import load_dotenv
load_dotenv()
from zhipuai import ZhipuAI

client = ZhipuAI(api_key=os.getenv("ZHIPU_API_KEY"))
res = client.chat.completions.create(
    model="glm-4-flash",
    messages=[{"role":"user","content":"你是哪家大模型?"}]
)
print(res.choices[0].message.content)




