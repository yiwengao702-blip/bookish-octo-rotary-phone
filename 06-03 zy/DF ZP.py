import os
from dotenv import load_dotenv

load_dotenv()



# 智谱
from zhipuai import ZhipuAI
zhipu_client = ZhipuAI(api_key=os.getenv("ZHIPU_API_KEY"))

def call_zhipu(prompt):
    res = zhipu_client.chat.completions.create(
        model="glm-4-flash",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content

# 硅基流动
from openai import OpenAI
df_client = OpenAI(
    api_key=os.getenv("DF_API_KEY"),
    base_url="https://api.siliconflow.cn/v1"
)

def call_silicon(prompt):
    res = df_client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V4-Pro",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content



if __name__ == "__main__":
    print("【智谱输出】")
    print(call_zhipu("你好！你是哪家大模型"))

    # print("\n【硅基输出】")
    # print(call_silicon("你好，一句话介绍Python"))


