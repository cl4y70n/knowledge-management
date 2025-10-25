from langchain.vectorstores import Chroma

def create_vectorstore(docs, persist_dir="db"):
    vectorstore = Chroma.from_documents(docs, embedding=docs[0].metadata["embedding"], persist_directory=persist_dir)
    vectorstore.persist()
    return vectorstore

def search_vectorstore(vectorstore, query, k=5):
    return vectorstore.similarity_search(query, k=k)