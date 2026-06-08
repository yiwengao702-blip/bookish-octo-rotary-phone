from langchain_core.runnables import RunnableSequence, RunnableLambda

# sequence_chain = RunnableSequence(
#     first=RunnableLambda(lambda x: x.upper()),
#     middle=[RunnableLambda(lambda x: f"HELLO {x} !")],
#     last=RunnableLambda(lambda x: f"最终：{x}")
# )
chain = (
    RunnableLambda(lambda x: x.upper())
    | RunnableLambda(lambda x: f"HELLO {x} !")
    | RunnableLambda(lambda x: f"最终：{x}")
)
# result = sequence_chain.invoke("world")
result = chain.invoke("world")
print(result)
