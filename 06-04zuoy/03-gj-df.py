import asyncio
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
import time

load_dotenv()

llm = ChatOpenAI(
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    model="deepseek-ai/DeepSeek-V4-Flash"
)




# async def call_llm_async():
#     response = await llm.ainvoke("什么是LangChain？")
#     print(response.content)
#
#
# asyncio.run(call_llm_async())


# prompts = [
#     "用一句话介绍一下北京",
#     "用一句话介绍一下上海",
#     "用一句话介绍一下西宁",
#     "用一句话介绍一下深圳",
#     "用一句话介绍一下塔里木"
# ]

# def test_sync_invoke():
#     print("=== 同步 invoke ===")
#     start_time = time.time()
#
#     for i, prompt in enumerate(prompts):
#         print(f"  [同步] 正在发送第 {i + 1} 个请求...")
#         llm.invoke(prompt)
#
#     print(f"总耗时: {time.time() - start_time:.2f} 秒\n")


# async def test_async_ainvoke():
#     print("=== 异步 ainvoke ===")
#     start_time = time.time()
#
#     print("  [异步] 瞬间派发 5 个请求...")
#     tasks = [llm.ainvoke(prompt) for prompt in prompts]
#     results = await asyncio.gather(*tasks)
#
#     for r in results:
#         print(f"  回答: {r.content[:20]}...")
#
#     print(f"总耗时: {time.time() - start_time:.2f} 秒\n")
#
#
# async def main():
#     test_sync_invoke()  # 先跑同步
#     await test_async_ainvoke()  # 再跑异步
#
#
# asyncio.run(main())


# def streaming_example():
#
#     print("AI回答: ")
#     full_message = None
#     for chunk in llm.stream("请写40首关于春夏秋冬的诗加诗名"):
#
#         full_message = chunk if full_message is None else full_message + chunk
#         print(chunk.content, end="", flush=True)
#
#     print(f"\n\n完整消息:\n{full_message.content}")
#
#
# streaming_example()


#
# def batch_example():
#
#     questions = [
#         "什么是Python？",
#         "什么是JavaScript？",
#         "什么是Go语言？"
#     ]
#
#     responses = llm.batch(questions)
#     for q, r in zip(questions, responses):
#         print(f"Q: {q}")
#         print(f"A: {r.content}\n")
#
# batch_example()


