
from src.embedding import generate_query_embedding
from src.vector_store import load_vector_store
from src.retriever import retrieve_chunks


# Load previously saved document vectors
vectors, metadata = load_vector_store()


# Ask a question
query = "What are the applications of Artificial Intelligence?"


# Convert the question into an embedding
print("\nGenerating question embedding...")

query_embedding = generate_query_embedding(query)


# Retrieve the three most relevant chunks
print("\nSearching for relevant information...")

results = retrieve_chunks(
    query_embedding,
    vectors,
    metadata,
    top_k=3
)


# Display retrieved results
print("\nRetrieved Results:")

for result in results:

    print("\n------------------------------")

    print("Chunk ID:", result["chunk_id"])

    print("Page Number:", result["page_number"])

    print("Similarity Score:", round(result["similarity_score"], 4))

    print("Text:", result["text"][:300])


print("\nRetrieval completed successfully!")
