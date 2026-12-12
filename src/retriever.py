
import numpy as np


def retrieve_chunks(query_embedding, vectors, metadata, top_k=3):

    # Convert inputs to NumPy arrays
    query_embedding = np.asarray(query_embedding, dtype=np.float32)
    vectors = np.asarray(vectors, dtype=np.float32)

    # Validate empty storage
    if vectors.size == 0:
        return []

    # Validate dimensions
    if vectors.ndim != 2:
        raise ValueError("Document vectors must be a 2D array.")

    if query_embedding.ndim != 1:
        raise ValueError("Query embedding must be a 1D array.")

    if len(vectors) != len(metadata):
        raise ValueError("Vectors and metadata do not match.")

    if query_embedding.shape[0] != vectors.shape[1]:
        raise ValueError(
            "Query and document embedding dimensions do not match."
        )

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Calculate vector magnitudes
    query_norm = np.linalg.norm(query_embedding)
    vector_norms = np.linalg.norm(vectors, axis=1)

    if query_norm == 0:
        raise ValueError("Query embedding cannot be a zero vector.")

    # Avoid division by zero
    safe_norms = np.where(vector_norms == 0, 1e-10, vector_norms)

    # Calculate cosine similarity
    similarities = np.dot(vectors, query_embedding) / (
        safe_norms * query_norm
    )

    # Get positions of the most relevant chunks
    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:

        result = metadata[index].copy()

        result["similarity_score"] = float(similarities[index])

        results.append(result)

    return results
