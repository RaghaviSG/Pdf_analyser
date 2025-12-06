from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import streamlit as st

def get_qa_chain(vector_store):
    try:
        # LLM
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0.2,
            convert_system_message_to_human=True
        )

        # Prompt Template
        template = """Use the following pieces of context to answer the question at the end. 
        If you don't know the answer, just say that you don't know, don't try to make up an answer. 
        Keep the answer concise.
        
        Context: {context}
        
        Question: {question}
        
        Helpful Answer:"""
        
        QA_CHAIN_PROMPT = PromptTemplate.from_template(template)

        # Retriever
        retriever = vector_store.as_retriever(
            search_kwargs={"k": 4}
        )

        # RetrievalQA Chain
        chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": QA_CHAIN_PROMPT}
        )

        return chain
        
    except Exception as e:
        st.error(f"Error creating QA chain: {e}")
        return None
