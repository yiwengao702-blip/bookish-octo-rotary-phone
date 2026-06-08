from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import AIMessage, HumanMessage

# prompt = ChatPromptTemplate.from_messages([
#     ("system", "你是AI助手"),
#     MessagesPlaceholder(variable_name="history"),
#     ("human", "{input}")
# ])

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是AI助手"),
    ("placeholder", "{history}"),
    ("human", "{input}")
])

messages = prompt.invoke({
    "history": [
        HumanMessage(content="什么是Python？"),
        AIMessage(content="Python是一种通用编程语言。"),
    ],
    "input": "它有什么特点？"
})
print(messages)
