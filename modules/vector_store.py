from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import streamlit as st

def create_vector_store(text):
    try:
        # Split text
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = splitter.split_text(text)

        # Embeddings using Gemini
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

        # Create FAISS Vector Store
        vectorstore = FAISS.from_texts(chunks, embeddings)
        return vectorstore
        
    except Exception as e:
        st.error(f"Error creating vector store: {e}")
        return None

