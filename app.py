import streamlit as st
import os
import time
from modules.pdf_loader import extract_text_from_pdf
from modules.vector_store import create_vector_store
from modules.rag_chain import get_qa_chain
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium UI
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #e2e8f0;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #374151;
    }
    
    /* Headers */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #f8fafc;
        font-weight: 700;
    }
    
    /* Chat Messages */
    .stChatMessage {
        background-color: rgba(30, 41, 59, 0.5);
        border-radius: 12px;
        border: 1px solid #334155;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    
    /* Input Field */
    .stTextInput input {
        background-color: #1e293b;
        color: #f8fafc;
        border: 1px solid #475569;
        border-radius: 8px;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(to right, #3b82f6, #2563eb);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.2s;
    }
    .stButton button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
    }
    
    /* Success/Error Messages */
    .stSuccess, .stError, .stInfo {
        border-radius: 8px;
        opacity: 0.9;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chain" not in st.session_state:
    st.session_state.chain = None
if "processing" not in st.session_state:
    st.session_state.processing = False

# Sidebar
with st.sidebar:
    st.title("🧠 DocuMind AI")
    st.markdown("---")
    
    # API Key Check
    if "GOOGLE_API_KEY" not in os.environ:
        st.error("⚠ API Key Missing")
        st.info("Set GOOGLE_API_KEY in .env")
        st.stop()
    
    st.subheader("📁 Knowledge Base")
    uploaded_file = st.file_uploader("Upload PDF Document", type="pdf")
    
    if uploaded_file and not st.session_state.chain:
        with st.spinner("Processing document..."):
            try:
                # Process PDF
                text = extract_text_from_pdf(uploaded_file)
                vector_store = create_vector_store(text)
                st.session_state.chain = get_qa_chain(vector_store)
                st.success("Document processed!")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    if st.session_state.chain:
        st.success("✅ System Ready")
        if st.button("Clear Conversation"):
            st.session_state.messages = []
            st.rerun()

    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    debug_mode = st.toggle("Debug Mode", value=False)

# Main Chat Interface
st.title("💬 Chat with your Document")
st.markdown("Ask questions and get instant answers from your PDF.")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("What would you like to know?"):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    if st.session_state.chain:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    start_time = time.time()
                    response = st.session_state.chain.invoke({"query": prompt})
                    result = response.get("result", response)
                    
                    st.markdown(result)
                    st.session_state.messages.append({"role": "assistant", "content": result})
                    
                    if debug_mode:
                        end_time = time.time()
                        st.caption(f"⏱ Response time: {end_time - start_time:.2f}s")
                        
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    else:
        with st.chat_message("assistant"):
            st.warning("Please upload a PDF document first to start chatting.")