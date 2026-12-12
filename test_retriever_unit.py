
import numpy as np
from src.retriever import retrieve_chunks

# Three sample document embeddings
vectors = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.8, 0.2, 0.0]
], dtype=np.float32)

# Sample question embedding
query_embedding = np.array(
    [1.0, 0.0, 0.0],
    dtype=np.float32
)

# Sample document information
metadata = [
    {"text": "Artificial Intelligence"},
    {"text": "Database Management"},
    {"text": "Machine Learning"}
]

# Retrieve relevant documents
results = retrieve_chunks(
    query_embedding,
    vectors,
    metadata,
    top_k=3
)

print("\nRETRIEVAL RESULTS")

for result in results:
    print(
        result["text"],
        "->",
        round(result["similarity_score"], 4)
    )

# Verify ranking
assert results[0]["text"] == "Artificial Intelligence"
assert results[0]["similarity_score"] > 0.99

print("\nRETRIEVER TEST PASSED!")
