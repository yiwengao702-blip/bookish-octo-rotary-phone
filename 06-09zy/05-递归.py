from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

docs = UnstructuredWordDocumentLoader(
    file_path=r"D:\uv_mon\langchain-course\06-09zy\sample.docx",
    mode="single"
).load()

chunks = RecursiveCharacterTextSplitter(
    separators=["\n\n", "\n", "。", "！", "？", "……", "，", ""],
    chunk_size=400,
    chunk_overlap=50,
    length_function=len,
).split_documents(docs)

print(f"切分得到 {len(chunks)} 个文本块\n")

for i, chunk in enumerate(chunks[:5]):
    print(f"--- Chunk {i} ---")
    print(chunk.page_content)
    print("metadata:", chunk.metadata)
    print("---------------\n")