from langchain_core.runnables import RunnablePassthrough,RunnableParallel

chain = RunnablePassthrough()
result = chain.invoke({'key':'value'})

chain = RunnableParallel(
    original = RunnableParallel(),
    uppercase=lambda x: x['text'].upper(),
)
result = chain.invoke({'text':'hello'})
print(result)

