
import streamlit as st
from src.rag_pipeline import ask_question
from src.document_processor import process_uploaded_pdfs
from src.vector_store import (
    save_uploaded_vector_store,
    load_uploaded_vector_store,
    remove_uploaded_document
)


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="NEXUS AI | Document Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #172554 0%, transparent 38%),
        radial-gradient(ellipse at 90% 10%, #312e81 0%, transparent 32%),
        #080D19;
    color: #E2E8F0;
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1150px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #0B1020);
    border-right: 1px solid rgba(148,163,184,0.15);
}

/* Main heading */
.hero-title {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.gradient-text {
    background: linear-gradient(90deg, #60A5FA, #A78BFA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 15px;
    color: #94A3B8;
    margin-bottom: 25px;
}

/* Status badge */
.status-pill {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 30px;
    background: rgba(34,197,94,0.10);
    border: 1px solid rgba(34,197,94,0.25);
    color: #4ADE80;
    font-size: 12px;
    margin-bottom: 18px;
}

/* Feature cards */
.feature-card {
    background: rgba(30,41,59,0.55);
    border: 1px solid rgba(148,163,184,0.15);
    border-radius: 15px;
    padding: 18px;
    min-height: 125px;
}

.feature-icon {
    font-size: 23px;
    margin-bottom: 10px;
}

.feature-title {
    color: #F1F5F9;
    font-size: 15px;
    font-weight: 700;
}

.feature-description {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 6px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: rgba(30,41,59,0.45);
    border: 1px solid rgba(148,163,184,0.12);
    border-radius: 15px;
    padding: 14px;
    margin-bottom: 12px;
}

/* General text */
.stMarkdown p,
.stMarkdown li,
.stMarkdown strong {
    color: #E2E8F0;
}

/* Expanders */
[data-testid="stExpander"] {
    background: rgba(30,41,59,0.65);
    border: 1px solid rgba(96,165,250,0.2);
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #BFDBFE !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #2563EB, #7C3AED);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 9px 16px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border: 1px solid #93C5FD;
    box-shadow: 0 0 18px rgba(96,165,250,0.3);
    color: white;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid rgba(96,165,250,0.35);
    border-radius: 15px;
}

/* Divider */
hr {
    border-color: rgba(148,163,184,0.15);
}


/* Make the application fill the screen */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #080D19 !important;
    min-height: 100vh;
}

/* Remove the white top header */
header[data-testid="stHeader"] {
    background: #080D19 !important;
}

/* Toolbar background */
[data-testid="stToolbar"] {
    background: transparent !important;
}

/* Remove white bottom chat container */
[data-testid="stBottom"] {
    background: #080D19 !important;
}

/* Remove inner white background */
[data-testid="stBottom"] > div {
    background: #080D19 !important;
}

/* Chat input container */
[data-testid="stChatInput"] {
    background: #111827 !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 14px !important;
}

/* Chat input text */
[data-testid="stChatInput"] textarea {
    background: #111827 !important;
    color: #FFFFFF !important;
}

/* Main content background */
[data-testid="stAppViewContainer"] .main {
    background: transparent !important;
}

/* Full screen layout */
.block-container {
    max-width: 100% !important;
    padding-left: 4rem !important;
    padding-right: 4rem !important;
}


/* Fix the bottom chat input completely */
[data-testid="stBottom"] {
    background: #080D19 !important;
    background-color: #080D19 !important;
}

[data-testid="stBottom"] > div {
    background: #080D19 !important;
}

[data-testid="stChatInput"] {
    background: #111827 !important;
    background-color: #111827 !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 14px !important;
    box-shadow: 0 0 15px rgba(59,130,246,0.12) !important;
}

[data-testid="stChatInput"] > div {
    background: #111827 !important;
    border: none !important;
}

[data-testid="stChatInput"] [data-baseweb="textarea"] {
    background: #111827 !important;
}

[data-testid="stChatInput"] textarea {
    background: #111827 !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    caret-color: #60A5FA !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    background: #2563EB !important;
    color: white !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SESSION STATE
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "custom_vectors" not in st.session_state:
    st.session_state.custom_vectors = None

if "custom_metadata" not in st.session_state:
    st.session_state.custom_metadata = None

if "uploaded_documents" not in st.session_state:
    st.session_state.uploaded_documents = []


# ----------------------------------
# LOAD PERSISTENT UPLOADED DOCUMENTS
# ----------------------------------

if "uploaded_store_checked" not in st.session_state:

    try:
        saved_vectors, saved_metadata = load_uploaded_vector_store()

        if saved_vectors is not None:

            st.session_state.custom_vectors = saved_vectors
            st.session_state.custom_metadata = saved_metadata

            # Reconstruct document information
            documents = {}

            for item in saved_metadata:

                filename = item["source_filename"]

                if filename not in documents:
                    documents[filename] = {
                        "filename": filename,
                        "pages": set(),
                        "chunks": 0
                    }

                documents[filename]["pages"].add(
                    item["page_number"]
                )

                documents[filename]["chunks"] += 1

            st.session_state.uploaded_documents = [
                {
                    "filename": doc["filename"],
                    "pages": len(doc["pages"]),
                    "chunks": doc["chunks"]
                }
                for doc in documents.values()
            ]

    except Exception as error:
        st.warning(f"Could not load saved documents: {error}")

    st.session_state.uploaded_store_checked = True


# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    st.markdown("""
    <div style="padding: 10px 0 25px 0;">
        <div style="font-size:30px;">✦</div>
        <div style="font-size:22px;font-weight:800;color:#F8FAFC;">
            NEXUS <span style="color:#60A5FA;">AI</span>
        </div>
        <div style="font-size:11px;color:#64748B;letter-spacing:2px;">
            DOCUMENT INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()


st.markdown("### Workspace")

st.markdown("#### 📚 Knowledge Base")

uploaded_files = st.file_uploader(
    "Upload research PDFs",
    type=["pdf"],
    accept_multiple_files=True,
    key="pdf_uploader"
)

if st.button("⚡ Process Documents", use_container_width=True):

    if uploaded_files:

        with st.spinner("Reading PDFs and generating embeddings..."):

            try:

                custom_vectors, custom_metadata, document_info = (
                    process_uploaded_pdfs(uploaded_files)
                )
                # Save uploaded documents permanently
                save_uploaded_vector_store(
                custom_vectors,
                custom_metadata
                )

                st.session_state.custom_vectors = custom_vectors
                st.session_state.custom_metadata = custom_metadata
                st.session_state.uploaded_documents = document_info

                st.session_state.messages = []

                st.success("Documents processed successfully!")

            except Exception as error:

                st.error(f"Document processing failed: {error}")

    else:
        st.warning("Please upload at least one PDF.")

# Display active documents

if st.session_state.uploaded_documents:

    st.markdown("#### Indexed Documents")

    st.caption(
    f"📚 Total documents: {len(st.session_state.uploaded_documents)}"
    )

    st.caption(
    f"🧩 Total chunks: {len(st.session_state.custom_metadata)}"
    )

    for index, document in enumerate(
        st.session_state.uploaded_documents
    ):

        st.markdown(f"📄 **{document['filename']}**")

        st.caption(
            f"{document['pages']} pages · "
            f"{document['chunks']} chunks · Indexed"
        )

        if st.button(
            f"🗑️ Remove {document['filename']}",
            key=f"remove_document_{index}",
            use_container_width=True
        ):

            try:
                remaining_vectors, remaining_metadata = (
                    remove_uploaded_document(document["filename"])
                )

                st.session_state.custom_vectors = remaining_vectors
                st.session_state.custom_metadata = remaining_metadata

                # Rebuild the document list
                remaining_documents = {}

                for item in remaining_metadata or []:

                    filename = item["source_filename"]

                    if filename not in remaining_documents:
                        remaining_documents[filename] = {
                            "filename": filename,
                            "pages": set(),
                            "chunks": 0
                        }

                    remaining_documents[filename]["pages"].add(
                        item["page_number"]
                    )

                    remaining_documents[filename]["chunks"] += 1

                st.session_state.uploaded_documents = [
                    {
                        "filename": doc["filename"],
                        "pages": len(doc["pages"]),
                        "chunks": doc["chunks"]
                    }
                    for doc in remaining_documents.values()
                ]

                st.session_state.messages = []

                st.success("Document removed successfully!")
                st.rerun()

            except Exception as error:
                st.error(f"Could not remove document: {error}")

    st.caption(
        f"Total vectors: {len(st.session_state.custom_metadata)}"
    )

    if st.button(
        "↩ Use Original Knowledge Base",
        use_container_width=True
    ):

        st.session_state.custom_vectors = None
        st.session_state.custom_metadata = None
        st.session_state.uploaded_documents = []
        st.session_state.messages = []

        st.rerun()

else:

    st.info("Using your original AI research paper.")



    st.write("")

    st.markdown("### System status")

    st.markdown("""
    <div style="color:#4ADE80;font-size:13px;">
        ● Vector database connected
    </div>
    <div style="color:#4ADE80;font-size:13px;margin-top:8px;">
        ● Gemini AI available
    </div>
    <div style="color:#4ADE80;font-size:13px;margin-top:8px;">
        ● RAG pipeline active
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.markdown("### Conversation")

    st.caption(
        f"{len(st.session_state.messages)} messages in this session"
    )

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.write("")
    st.divider()

    st.markdown("""
    <div style="color:#64748B;font-size:11px;text-align:center;">
        POWERED BY GEMINI + RETRIEVAL AUGMENTED GENERATION
        <br><br>
        Built with Python and Streamlit
    </div>
    """, unsafe_allow_html=True)


# ----------------------------------
# MAIN HEADER
# ----------------------------------

st.markdown("""
<div style="margin-bottom:10px;">
    <span class="status-pill">● SYSTEM ONLINE</span>
</div>

<div class="hero-title">
    Your Knowledge.<br>
    <span class="gradient-text">Intelligently Connected.</span>
</div>

<div class="hero-subtitle">
    Ask questions, explore your documents and discover
    reliable answers backed by your knowledge base.
</div>
""", unsafe_allow_html=True)


# ----------------------------------
# FEATURE CARDS
# ----------------------------------

if not st.session_state.messages:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧠</div>
            <div class="feature-title">Semantic Search</div>
            <div class="feature-description">
                Understand questions by meaning, not just keywords.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">Source Citations</div>
            <div class="feature-description">
                Explore the retrieved document pages behind answers.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🛡️</div>
            <div class="feature-title">Grounded Answers</div>
            <div class="feature-description">
                Answer using your document context, not outside knowledge.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("#### ✨ Start exploring")

    st.caption("Try asking one of these questions:")

    example_questions = [
        "What are the applications of Artificial Intelligence?",
        "How is AI used in medicine?",
        "What are the applications of AI in heavy industries?"
    ]

    for question in example_questions:
        if st.button(question, use_container_width=True):
            st.session_state.pending_question = question
            st.rerun()


# ----------------------------------
# DISPLAY CHAT HISTORY
# ----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            with st.expander(
                f"📚 View sources ({len(sources)})"
            ):

                if sources:

                    for source in sources:
                        st.markdown(
                            f"📄 **Source: {source['source_filename']}**"
                        )

                        st.markdown(
                            f"**PDF Page {source['page_number']}**"
                        )

                        st.caption(
                            f"Chunk {source['chunk_id']} · "
                            f"Similarity: "
                            f"{source['similarity_score']:.4f}"
                        )

                        st.write(source["text"])
                        st.divider()

                else:
                    st.info("No relevant sources found.")


# ----------------------------------
# CHAT INPUT
# ----------------------------------

user_question = st.chat_input(
    "Ask anything about your research document..."
)

if "pending_question" in st.session_state:
    user_question = st.session_state.pop("pending_question")


# ----------------------------------
# PROCESS QUESTION
# ----------------------------------

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base and thinking..."):

            try:

                result = ask_question(
    user_question,
    custom_vectors=st.session_state.custom_vectors,
    custom_metadata=st.session_state.custom_metadata
)


                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                with st.expander(
                    f"📚 Sources & References ({len(sources)})",
                    expanded=False
                ):

                    if sources:

                        for index, source in enumerate(sources, start=1):

                            with st.container(border=True):

                                st.markdown(
                                    f"**📄 Source {index}: "
                                    f"{source.get('source_filename', 'Original document')}**"
                                )

                                col1, col2, col3 = st.columns(3)

                                with col1:
                                    st.caption(
                                        f"📑 Page: {source.get('page_number', 'N/A')}"
                                    )

                                with col2:
                                    st.caption(
                                        f"🧩 Chunk: {source.get('chunk_id', 'N/A')}"
                                    )

                                with col3:
                                    score = source.get("similarity_score", 0.0)

                                    st.caption(
                                        f"🎯 Similarity: {score:.4f}"
                                    )

                                st.markdown("**Retrieved document content:**")

                                st.write(
                                    source.get("text", "No source text available.")
                                )

                    else:
                        st.info("No relevant sources found.")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                st.error(f"An error occurred: {error}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": "Sorry, I couldn't process your question. Please try again.",
                    "sources": []
                })
