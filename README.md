\# NEXUS AI — Grounded RAG Assistant



\*\*Your Knowledge. Intelligently Connected.\*\*



NEXUS AI is an AI-powered document intelligence application that allows users to upload PDF documents, ask natural-language questions, and receive context-aware answers grounded in document content with source references.



Built using Python, Retrieval-Augmented Generation (RAG), Google Gemini and Streamlit, NEXUS AI aims to make information retrieval from documents more accurate, transparent and accessible.



<p align="center">

&#x20; <a href="YOUR\_STREAMLIT\_APP\_URL">Live Application</a> •

&#x20; <a href="https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant">GitHub Repository</a>

</p>



> \*\*Project status:\*\* Working deployed application. Advanced retrieval, backend architecture, security and production-readiness improvements are planned.



\## Overview



Searching through lengthy PDF documents manually can be time-consuming. General-purpose AI chatbots may also produce answers that are not supported by a user's documents.



NEXUS AI addresses this problem through a document-grounded RAG pipeline.



Instead of relying exclusively on an LLM's pretrained knowledge, the application retrieves relevant passages from uploaded documents and uses them as context for answer generation.



\## Key Features



\- \*\*PDF Document Upload:\*\* Upload PDF documents through an interactive interface.

\- \*\*Document Processing:\*\* Extract text and divide documents into smaller chunks.

\- \*\*AI Embeddings:\*\* Generate semantic embeddings using Google's Gemini embedding model.

\- \*\*Vector Similarity Search:\*\* Retrieve relevant document chunks based on the user's question.

\- \*\*Grounded Answer Generation:\*\* Generate answers using retrieved document context through Google Gemini.

\- \*\*Source Citations:\*\* Display supporting document names and page references.

\- \*\*Insufficient Context Handling:\*\* Avoid generating answers when relevant document information cannot be retrieved.

\- \*\*Document Management:\*\* View uploaded documents and remove individual documents.

\- \*\*Persistent Local Storage:\*\* Save uploaded document embeddings and metadata locally.

\- \*\*Interactive Web Interface:\*\* Access the application through a Streamlit interface.



\## System Architecture



```mermaid

flowchart TD

&#x20;   A\[User uploads PDF] --> B\[PDF Text Extraction]

&#x20;   B --> C\[Text Chunking]

&#x20;   C --> D\[Gemini Embeddings]

&#x20;   D --> E\[Vector Storage]



&#x20;   F\[User Question] --> G\[Query Embedding]

&#x20;   G --> H\[Similarity-based Retrieval]

&#x20;   E --> H



&#x20;   H --> I\[Similarity Threshold]

&#x20;   I --> J\[Relevant Context]

&#x20;   J --> K\[Gemini LLM]

&#x20;   K --> L\[Grounded Answer]

&#x20;   L --> M\[Source Citations]

```



\## Technology Stack



| Category | Technologies |

|---|---|

| Programming Language | Python |

| Frontend | Streamlit |

| LLM Integration | Google Gemini API |

| Embedding Model | `gemini-embedding-001` |

| Vector Processing | NumPy |

| PDF Processing | PyMuPDF |

| Similarity Retrieval | Vector similarity search |

| Metadata Storage | JSON |

| Vector Persistence | NumPy files |

| Environment Management | Python virtual environment, python-dotenv |

| Version Control | Git and GitHub |

| Deployment | Streamlit Community Cloud |



\## RAG Pipeline



NEXUS AI follows a retrieval-augmented generation workflow.



\### 1. Document Ingestion

Users upload PDF documents. The application extracts their text and associated page information.



\### 2. Text Chunking

Extracted text is divided into smaller chunks to support efficient retrieval and provide relevant context to the language model.



\### 3. Embedding Generation

The Gemini embedding model converts document chunks into numerical vector representations.



\### 4. Vector Storage

Embeddings and associated metadata are stored for subsequent retrieval.



\### 5. Query Processing

The user's question is converted into an embedding using the retrieval query task type.



\### 6. Similarity-based Retrieval

The application compares the query embedding against stored document embeddings and retrieves the most relevant chunks.



\### 7. Grounded Generation

Retrieved document passages are provided to Gemini as context. The model is instructed to answer using the supplied evidence rather than outside knowledge.



\### 8. Citation Generation

The application returns source information, including document names and page numbers, alongside the generated answer.



\## Project Structure



```text

NEXUS-AI-Grounded-RAG-Assistant/

│

├── app.py

├── requirements.txt

├── .gitignore

│

├── src/

│   ├── \_\_init\_\_.py

│   ├── config.py

│   ├── document\_loader.py

│   ├── document\_processor.py

│   ├── text\_chunker.py

│   ├── embedding.py

│   ├── vector\_store.py

│   ├── retriever.py

│   ├── generator.py

│   ├── rag\_pipeline.py

│   └── citations.py

│

├── vector\_store/

│   ├── embeddings.npy

│   └── metadata.json

│

└── test\_\*.py

```



\*The vector store files are generated data and may not be included in the GitHub repository.\*



\## Installation and Setup



\### Prerequisites



\- Python 3.10 or later

\- Git

\- Google Gemini API key



\### 1. Clone the repository



```bash

git clone https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant.git



cd NEXUS-AI-Grounded-RAG-Assistant

```



\### 2. Create a virtual environment



Windows PowerShell:



```powershell

py -3.12 -m venv venv



.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

python -m pip install --upgrade pip



pip install -r requirements.txt

```



\### 4. Configure environment variables



Create a `.env` file in the project root directory:



```env

GEMINI\_API\_KEY=your\_actual\_gemini\_api\_key

```



Get an API key from:



https://aistudio.google.com/apikey



\*\*Security:\*\* Never commit `.env` files or expose API keys in source code or public repositories.



\### 5. Run the application



```bash

python -m streamlit run app.py

```



Open the local application:



```text

http://localhost:8501

```



\## Running Tests



The repository includes tests covering major application components, including:



\- Document loading

\- Text chunking

\- Embedding generation

\- Vector storage

\- Retrieval

\- Citation generation

\- RAG pipeline

\- Uploaded document persistence



Run the test suite using:



```bash

python -m pytest -v

```



Some tests that interact with external APIs may require valid API credentials and available API quota.



\## Current Limitations



NEXUS AI is an actively evolving project. The current implementation has several areas for improvement:



\- Retrieval currently relies on vector similarity rather than hybrid keyword and semantic search.

\- Advanced reranking is not yet implemented.

\- Evaluation of retrieval quality and answer faithfulness needs to be expanded.

\- The current local file-based storage is not suitable for reliable multi-instance production deployment.

\- Authentication and multi-user document isolation are not yet implemented.

\- Advanced monitoring, rate limiting and production security controls are planned.



These limitations form part of the project's ongoing engineering roadmap.



\## Future Development Roadmap



| Planned Enhancement | Objective |

|---|---|

| Hybrid Search | Combine semantic retrieval and BM25 keyword search |

| Reranking | Improve relevance of retrieved passages |

| Query Rewriting | Improve retrieval for ambiguous questions |

| Advanced RAG Evaluation | Measure retrieval and answer quality |

| Multi-document Reasoning | Answer questions across multiple documents |

| FastAPI Backend | Introduce a dedicated backend API |

| PostgreSQL | Manage application and document metadata |

| Vector Database | Introduce scalable vector storage |

| Authentication | Support secure user accounts |

| Docker | Containerize the application |

| CI/CD | Automate testing and deployment |

| Monitoring | Track errors, latency and model usage |



\## Author



\*\*R. Srujan\*\*



B.Tech Computer Science and Engineering | Machine Learning Specialization



Interested in Artificial Intelligence, Generative AI, Retrieval-Augmented Generation and AI Engineering.



\- GitHub: https://github.com/rsrujan

\- Project Repository: https://github.com/rsrujan/NEXUS-AI-Grounded-RAG-Assistant



\---



\*\*NEXUS AI — Turning documents into intelligent, evidence-backed knowledge.\*\*

