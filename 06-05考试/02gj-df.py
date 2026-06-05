import os
import asyncio
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


async def main():
    llm = ChatOpenAI(
        base_url=os.getenv("DF_BASE_URL"),
        api_key=os.getenv("DF_API_KEY"),
        model="deepseek-ai/DeepSeek-V4-Flash"
    )

    questions = [
        "写关于爱情的古诗",
        "用三句话介绍人工智能",
        "简述大模型是什么"
    ]

    tasks = [llm.ainvoke(q) for q in questions]
    answers = await asyncio.gather(*tasks)

    total_input = 0
    total_output = 0

    for i in range(3):
        q = questions[i]
        ans = answers[i]

        print(f"\n---第{i + 1}个问题---")
        print("问题:", q)
        print("回答:", ans.content)

        token = ans.usage_metadata
        in_token = token["input_tokens"]
        out_token = token["output_tokens"]

        total_input += in_token
        total_output += out_token

    print("\n-----Token总和-----")
    print(f"总输入Token:{total_input}")
    print(f"总输出Token:{total_output}")
    print(f"总共消耗Token:{total_input + total_output}")


if __name__ == "__main__":
    asyncio.run(main())
