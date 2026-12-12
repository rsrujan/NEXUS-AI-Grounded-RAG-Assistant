
from src.embedding import generate_query_embedding
from src.vector_store import load_vector_store
from src.retriever import retrieve_chunks
from src.generator import generate_answer


# Step 1: Load saved document vectors
vectors, metadata = load_vector_store()


# Step 2: Ask a question
query = "What are the applications of Artificial Intelligence?"


# Step 3: Convert question into embedding
print("\nGenerating question embedding...")

query_embedding = generate_query_embedding(query)


# Step 4: Retrieve relevant chunks
print("\nRetrieving relevant information...")

retrieved_chunks = retrieve_chunks(
    query_embedding,
    vectors,
    metadata,
    top_k=3
)


# Step 5: Generate answer using Gemini
print("\nGenerating answer using Gemini...")

answer = generate_answer(
    query,
    retrieved_chunks
)


# Step 6: Display final answer
print("\n========== FINAL ANSWER ==========\n")

print(answer)

print("\n==================================")

print("\nRAG generation completed successfully!")
