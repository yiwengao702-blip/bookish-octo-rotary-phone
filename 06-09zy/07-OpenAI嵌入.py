from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("King_API_KEY")
base_url = os.getenv("King_BASE_URL")

embeddings = OpenAIEmbeddings(
    model="BAAI/bge-m3",
    api_key=api_key,
    base_url=base_url,
    timeout=30
)

query = "什么是人工智能？"
docs = [
    "人工智能是计算机科学的一个分支",
    "机器学习是人工智能的子领域",
]

query_vector = embeddings.embed_query(query)
doc_vectors = embeddings.embed_documents(docs)

print("=== 查询向量 ===")
print(f"查询文本: {query}")
print(f"向量维度: {len(query_vector)}")
print("-" * 50)

print("=== 文档向量 ===")
for i, (text, vec) in enumerate(zip(docs, doc_vectors)):
    print(f"文档 {i}: {text}")
    print(f"向量维度: {len(vec)}")
    print("-" * 50)