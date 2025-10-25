import streamlit as st
from loader import load_document
from embeddings import generate_embeddings
from vectorstore import create_vectorstore, search_vectorstore
from rag_pipeline import create_rag_pipeline
from utils import log_query

st.title("Knowledge Management System (RAG Demo)")

uploaded_file = st.file_uploader("Upload a document", type=["pdf","docx","txt"])
if uploaded_file:
    docs = load_document(uploaded_file)
    docs = generate_embeddings(docs)
    vectorstore = create_vectorstore(docs)
    st.success("Document uploaded and embeddings created!")

query = st.text_input("Ask a question")
if query:
    rag = create_rag_pipeline(vectorstore)
    answer = rag.run(query)
    st.write("**Answer:**", answer)
    log_query(query, answer)