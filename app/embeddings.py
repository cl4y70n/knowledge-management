from langchain.embeddings import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def generate_embeddings(docs):
    for doc in docs:
        doc.metadata["embedding"] = embedding_model.embed_query(doc.page_content)
    return docs