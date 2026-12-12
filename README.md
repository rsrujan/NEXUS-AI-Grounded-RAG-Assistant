# NEXUS AI — Grounded RAG Assistant

<center>

[![NEXUS AI](https://img.shields.io/badge/NEXUS%20AI-Grounded%20RAG-1a73e8?style=for-the-badge)](https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant)
[![GitHub](https://img.shields.io/badge/GitHub-rsrujan-181717?style=for-the-badge&logo=github)](https://github.com/rsrujan)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)](https://python.org)

</center>

<br>

## 📄 Your Knowledge. Intelligently Connected.

**NEXUS AI** is an AI-powered document intelligence application that allows users to upload PDF documents, ask natural-language questions, and receive context-aware answers grounded in document content with source references.

Built using Python, Retrieval-Augmented Generation (RAG), Google Gemini and Streamlit, NEXUS AI aims to make information retrieval from documents more accurate, transparent and accessible.

<br>

## ✨ Key Features

- **PDF Document Upload**: Upload PDF documents through an interactive interface.
- **Document Processing**: Extract text and divide documents into smaller chunks.
- **AI Embeddings**: Generate semantic embeddings using Google's Gemini embedding model.
- **Vector Similarity Search**: Retrieve relevant document chunks based on the user's question.
- **Grounded Answer Generation**: Generate answers using retrieved document context through Google Gemini.
- **Source Citations**: Display supporting document names and page references.
- **Insufficient Context Handling**: Avoid generating answers when relevant document information cannot be retrieved.
- **Document Management**: View uploaded documents and remove individual documents.
- **Persistent Local Storage**: Save uploaded document embeddings and metadata locally.
- **Interactive Web Interface**: Access the application through a Streamlit interface.

<br>

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User uploads PDF] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Gemini Embeddings]
    D --> E[Vector Storage]
    F[User Question] --> G[Query Embedding]
    G --> H[Similarity-based Retrieval]
    E --> H
    H --> I[Similarity Threshold]
    I --> J[Relevant Context]
    J --> K[Gemini LLM]
    K --> L[Grounded Answer]
    L --> M[Source Citations]
    style A fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style B fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style C fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style D fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style E fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style F fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style G fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style H fill:#fff3e0,stroke:#fb8c00,stroke-width:2px
    style I fill:#fff3e0,stroke:#fb8c00,stroke-width:2px
    style J fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style K fill:#fff176,stroke:#f9a825,stroke-width:2px
    style L fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
    style M fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

<br>

## 📦 Technology Stack

| Category | Technologies |
|---|---|
| **Programming Language** | Python |
| **Frontend** | Streamlit |
| **LLM Integration** | Google Gemini API |
| **Embedding Model** | `gemini-embedding-001` |
| **Vector Processing** | NumPy |
| **PDF Processing** | PyMuPDF |
| **Similarity Retrieval** | Vector similarity search |
| **Metadata Storage** | JSON |
| **Vector Persistence** | NumPy files |
| **Environment Management** | Python virtual environment, python-dotenv |
| **Version Control** | Git and GitHub |
| **Deployment** | Streamlit Community Cloud |

<br>

## 🔄 RAG Pipeline

NEXUS AI follows a retrieval-augmented generation workflow.

### 1. Document Ingestion
Users upload PDF documents. The application extracts their text and associated page information.

### 2. Text Chunking
Extracted text is divided into smaller chunks to support efficient retrieval and provide relevant context to the language model.

### 3. Embedding Generation
The Gemini embedding model converts document chunks into numerical vector representations.

### 4. Vector Storage
Embeddings and associated metadata are stored for subsequent retrieval.

### 5. Query Processing
The user's question is converted into an embedding using the retrieval query task type.

### 6. Similarity-based Retrieval
The application compares the query embedding against stored document embeddings and retrieves the most relevant chunks.

### 7. Grounded Generation
Retrieved document passages are provided to Gemini as context. The model is instructed to answer using the supplied evidence rather than outside knowledge.

### 8. Citation Generation
The application returns source information, including document names and page numbers, alongside the generated answer.

<br>

## 📁 Project Structure

```text
NEXUS-AI-Grounded-RAG-Assistant/

├── app.py
├── requirements.txt
├── .gitignore

├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── document_loader.py
│   ├── document_processor.py
│   ├── text_chunker.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── generator.py
│   ├── rag_pipeline.py
│   └── citations.py

├── vector_store/
│   ├── embeddings.npy
│   └── metadata.json

└── test_*.py

*The vector store files are generated data and may not be included in the GitHub repository.*
```

<br>

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant.git
cd NEXUS-AI-Grounded-RAG-Assistant
```

### 2. Create a virtual environment

**Windows PowerShell:**

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

🔒 **Security**: Never commit `.env` files or expose API keys in source code or public repositories.

Get an API key from: [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local application: [`http://localhost:8501`](http://localhost:8501)

<br>

## 🧪 Running Tests

The repository includes tests covering major application components, including:

- Document loading
- Text chunking
- Embedding generation
- Vector storage
- Retrieval
- Citation generation
- RAG pipeline
- Uploaded document persistence

Run the test suite using:

```bash
python -m pytest -v
```

⚠️ Some tests that interact with external APIs may require valid API credentials and available API quota.

<br>

## ⚠️ Current Limitations

NEXUS AI is an actively evolving project. The current implementation has several areas for improvement:

- Retrieval currently relies on vector similarity rather than hybrid keyword and semantic search.
- Advanced reranking is not yet implemented.
- Evaluation of retrieval quality and answer faithfulness needs to be expanded.
- The current local file-based storage is not suitable for reliable multi-instance production deployment.
- Authentication and multi-user document isolation are not yet implemented.
- Advanced monitoring, rate limiting and production security controls are planned.

These limitations form part of the project's ongoing engineering roadmap.

<br>

## 🛣️ Future Development Roadmap

| Planned Enhancement | Objective |
|---|---|
| **Hybrid Search** | Combine semantic retrieval and BM25 keyword search |
| **Reranking** | Improve relevance of retrieved passages |
| **Query Rewriting** | Improve retrieval for ambiguous questions |
| **Advanced RAG Evaluation** | Measure retrieval and answer quality |
| **Multi-document Reasoning** | Answer questions across multiple documents |
| **FastAPI Backend** | Introduce a dedicated backend API |
| **PostgreSQL** | Manage application and document metadata |
| **Vector Database** | Introduce scalable vector storage |
| **Authentication** | Support secure user accounts |
| **Docker** | Containerize the application |
| **CI/CD** | Automate testing and deployment |
| **Monitoring** | Track errors, latency and model usage |

<br>

## 👨‍💻 Author

**R. Srujan**

B.Tech Computer Science and Engineering | Machine Learning Specialization

Interested in Artificial Intelligence, Generative AI, Retrieval-Augmented Generation and AI Engineering.

- GitHub: [https://github.com/rsrujan](https://github.com/rsrujan)
- Project Repository: [https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant](https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant)
- Live app link: https://nexus-ai-grounded-rag-assistant-jspj3mx8s9yuxdmh7vcvuh.streamlit.app/
<br>

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

<br>

## 🙏 Acknowledgments

- Google Gemini for LLM and embedding capabilities
- Streamlit for the interactive web framework
- PyMuPDF for PDF processing
- The open-source RAG community

<br>

<center>

**NEXUS AI — Turning documents into intelligent, evidence-backed knowledge.**

</center>
