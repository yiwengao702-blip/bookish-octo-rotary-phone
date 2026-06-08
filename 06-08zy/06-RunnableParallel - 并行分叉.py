# from langchain_core.runnables import RunnableParallel, RunnableLambda
#
# parallel_chain = RunnableParallel({
#     "length": RunnableLambda(lambda x: len(x)),
#     "uppercase": RunnableLambda(lambda x: x.upper()),
#     "reversed": RunnableLambda(lambda x: x[::-1]),
#     "word_count": RunnableLambda(lambda x: len(x.split()))
# })
#
# result = parallel_chain.invoke("Hello World LangChain")
#
# print(result)




from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()


llm = init_chat_model(
    model="deepseek-ai/DeepSeek-V4-Flash",
    model_provider="openai",
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
    temperature=0.0
)

paragraph_1_chain = (
    PromptTemplate.from_template("对这首诗做赏析，分析含义：{poem}")
    | llm | StrOutputParser()
)
paragraph_2_chain = (
    PromptTemplate.from_template("对这首诗做赏析，分析意境：{poem}")
    | llm | StrOutputParser()
)

summary_chain = (
    PromptTemplate.from_template(
        "第一种赏析：{paragraph_1}\n\n第二种赏析：{paragraph_2}\n\n请比较哪个更好，为什么"
    )
    | llm | StrOutputParser()
)

# 并行，汇总
full_chain = {
    "paragraph_1": paragraph_1_chain,
    "paragraph_2": paragraph_2_chain,
} | summary_chain

resp = full_chain.invoke({"poem": "北国风光，千里冰封，万里雪飘，望长城内外，惟余莽莽；大河上下，顿失滔滔。"})
print(resp)
