import os
from langchain_community.document_loaders import UnstructuredMarkdownLoader

def markdown_loader_demo(file_path: str):
    loader = UnstructuredMarkdownLoader(
        file_path,
        encoding="utf-8",
        mode="elements"
    )

    docs = loader.load()
    print(f"加载后的文档数{len(docs)}")
    for i, doc in enumerate(docs):
        print(f"--- Element {i} ---")
        print(doc.page_content)
        print("metadata:", doc.metadata)
        print("------------\n")

markdown_loader_demo("sample.md")