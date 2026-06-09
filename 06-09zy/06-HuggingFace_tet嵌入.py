def embedding_demo():
    from langchain_huggingface import HuggingFaceEmbeddings

    embed_model = HuggingFaceEmbeddings(
        model_name=r"D:\python\11-LangChain\课件及资料\模型\bge-base-zh-v1___5"
    )

    query = "你好，世界"
    query_result = embed_model.embed_query(query)
    print(len(query_result))
    print(query_result[0:10])

    docs = ["你好，世界", "你好，世界"]
    res = embed_model.embed_documents(docs)
    print(type(res))


embedding_demo()
