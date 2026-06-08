# from pydantic import BaseModel, Field
# from langchain_core.output_parsers import StrOutputParser
#
# parser = StrOutputParser()
#
# class User(BaseModel):
#     name: str
#     age: int
#     email: str = Field(description="用户的邮箱地址")
#
# user = User(name="张三", age=25, email="zhangsan@example.com")
# print(user.name)
# print(user.age)
#
# user2 = User(name="李四", age=30, email="lisi@example.com")
# print(user2.age)


from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field, field_validator
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

class MovieReview(BaseModel):
    title: str = Field(description="电影标题")
    rating: int = Field(description="评分，1-10分", ge=1, le=10)
    summary: str = Field(description="剧情简介")
    recommended: bool = Field(description="是否推荐")

    @field_validator('rating')
    @classmethod
    def rating_must_be_valid(cls, v):
        if v < 1 or v > 10:
            raise ValueError('评分必须在1-10之间')
        return v

llm = ChatOpenAI(
    model="deepseek-ai/DeepSeek-V4-Flash",
    temperature=0.0,
    base_url=os.getenv("DF_BASE_URL"),
    api_key=os.getenv("DF_API_KEY"),
)

parser = PydanticOutputParser(pydantic_object=MovieReview)

format_instructions = parser.get_format_instructions().replace("{", "{{").replace("}", "}}")

prompt = ChatPromptTemplate.from_messages([
    ("system", format_instructions),
    ("human", "评价电影《盗梦空间》")
])

chain = prompt | llm | parser
result = chain.invoke({})


print(f"电影: {result.title}, 评分: {result.rating}/10")
print(f"剧情简介: {result.summary}")
print(f"是否推荐: {result.recommended}")