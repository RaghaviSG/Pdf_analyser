# 🧠 DocuMind AI

DocuMind AI is a powerful RAG (Retrieval-Augmented Generation) application that allows you to chat with your PDF documents. Built with Streamlit and powered by Google's Gemini 1.5 Flash, it provides accurate and context-aware answers from your uploaded files.

## ✨ Features

*   **📄 PDF Analysis**: Upload any PDF document and instantly extract knowledge.
*   **💬 Interactive Chat**: Chat naturally with your document using a modern, premium interface.
*   **⚡ Fast & Efficient**: Powered by Gemini 1.5 Flash for rapid responses.
*   **🔍 Vector Search**: Uses FAISS for efficient similarity search and retrieval.
*   **🎨 Premium UI**: A polished, dark-themed user interface for a comfortable reading experience.
*   **🛠 Debug Mode**: View response times and system internals.

## 🚀 Getting Started

### Prerequisites

*   Python 3.10 or higher
*   A Google Cloud API Key (for Gemini)

### Installation

1.  **Clone the repository**
    ```bash
    git clone <your-repo-url>
    cd chatbot
    ```

2.  **Create a virtual environment (Optional but recommended)**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment**
    Create a `.env` file in the root directory and add your Google API key:
    ```env
    GOOGLE_API_KEY=your_api_key_here
    ```

### Running the App

You can start the application using the provided batch script (Windows) or directly via Streamlit:

**Option 1: Using Batch Script (Windows)**
```bash
run.bat
```

**Option 2: Using Command Line**
```bash
streamlit run app.py
```

## 📂 Project Structure

```
chatbot/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── .env                   # Environment variables (API Key)
├── run.bat                # Quick start script for Windows
└── modules/
    ├── pdf_loader.py      # PDF text extraction logic
    ├── vector_store.py    # FAISS vector store creation
    └── rag_chain.py       # RAG chain and LLM configuration
```

## 🛠 Technologies Used

*   [Streamlit](https://streamlit.io/) - Frontend framework
*   [LangChain](https://www.langchain.com/) - LLM orchestration
*   [Google Gemini](https://deepmind.google/technologies/gemini/) - LLM & Embeddings
*   [FAISS](https://github.com/facebookresearch/faiss) - Vector Database
*   [PyPDF2](https://pypi.org/project/PyPDF2/) - PDF Processing

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
