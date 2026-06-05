import os
import asyncio
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

async def create_song():
    llm = ChatOpenAI(
        base_url=os.getenv("DF_BASE_URL"),
        api_key=os.getenv("DF_API_KEY"),
        model="deepseek-ai/DeepSeek-V4-Flash"
    )

    ai_prompt = """请创作一首流行歌曲，包含：歌名、主歌、副歌、尾声，格式清晰工整"""

    resp = await llm.ainvoke(ai_prompt)

    song_content = resp.content

    usage = resp.usage_metadata
    input_token = usage["input_tokens"]
    output_token = usage["output_tokens"]
    total_token = input_token + output_token

    print('-----AI写歌-----\n', song_content)
    print('\n-----Token消耗-----')
    print(f'输入所耗费的Token: {input_token}')
    print(f'输出所耗费的Token: {output_token}')
    print(f'所耗费的Token合计: {total_token}')


if __name__ == '__main__':
    asyncio.run(create_song())