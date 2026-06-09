from pathlib import Path
from random import sample

from langchain_community.document_loaders import UnstructuredWordDocumentLoader

def word_loader_demo(file_path: str, start: int = 0, end: int = 20):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"文件不存在：{file_path.resolve()}")

    loader = UnstructuredWordDocumentLoader(
        file_path=str(file_path),
        mode='elements',
    )
    docs = loader.load()

    print(f"总共解析得到 {len(docs)} 个元素\n")
    end = min(end, len(docs))

    for i, doc in enumerate(docs[start:end], start=start):
        print(f"--- Element {i} ---")
        print(doc.page_content)
        print("metadata:", doc.metadata)
        print("----------\n")
word_loader_demo('sample.docx')