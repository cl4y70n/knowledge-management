from langchain.chains import RetrievalQA
from langchain.llms import HuggingFaceHub

def create_rag_pipeline(vectorstore):
    llm = HuggingFaceHub(repo_id="google/flan-t5-small", model_kwargs={"temperature":0})
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever())
    return qa