
from src.embedding import generate_query_embedding
from src.vector_store import load_vector_store
from src.retriever import retrieve_chunks
from src.generator import generate_answer
from src.citations import get_source_citations


# Load the original document database if it exists.
# The app can also start without a prebuilt database.
try:
    vectors, metadata = load_vector_store()
except FileNotFoundError:
    vectors, metadata = None, None
    print("No original vector database found. Starting with an empty knowledge base.")


SIMILARITY_THRESHOLD = 0.40


def ask_question(
    query,
    top_k=3,
    custom_vectors=None,
    custom_metadata=None
):

    if not query or not query.strip():
        raise ValueError("Question cannot be empty.")

    # Select which knowledge base to search
    active_vectors = (
        custom_vectors if custom_vectors is not None else vectors
    )

    active_metadata = (
        custom_metadata if custom_metadata is not None else metadata
    )

    # Handle an empty knowledge base
    if (
        active_vectors is None
        or active_metadata is None
        or len(active_vectors) == 0
        or len(active_metadata) == 0
    ):
        return {
            "answer": (
                "The provided documents do not contain "
                "enough information to answer this question."
            ),
            "sources": []
        }

    # Step 1: Generate question embedding
    query_embedding = generate_query_embedding(query)

    # Step 2: Retrieve relevant chunks
    retrieved_chunks = retrieve_chunks(
        query_embedding,
        active_vectors,
        active_metadata,
        top_k=top_k
    )

    # Step 3: Apply similarity threshold
    relevant_chunks = [
        chunk for chunk in retrieved_chunks
        if chunk["similarity_score"] >= SIMILARITY_THRESHOLD
    ]

    # Step 4: Handle insufficient information
    if not relevant_chunks:

        return {
            "answer": (
                "The provided documents do not contain "
                "enough information to answer this question."
            ),
            "sources": []
        }

    # Step 5: Generate answer
    answer = generate_answer(
        query,
        relevant_chunks
    )

    # Step 6: Generate source citations
    citations = get_source_citations(relevant_chunks)

    return {
        "answer": answer,
        "sources": citations
    }
