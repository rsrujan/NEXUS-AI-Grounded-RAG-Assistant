
import numpy as np

from src.vector_store import (
    save_uploaded_vector_store,
    load_uploaded_vector_store
)

# Create two dummy vectors with 768 dimensions
test_vectors = np.random.rand(2, 768).astype(np.float32)

# Create matching metadata
test_metadata = [
    {
        "chunk_id": 1001,
        "page_number": 1,
        "source_filename": "test_document.pdf",
        "text": "This is a test document."
    },
    {
        "chunk_id": 1002,
        "page_number": 2,
        "source_filename": "test_document.pdf",
        "text": "This is another test chunk."
    }
]

# Save test data
save_uploaded_vector_store(test_vectors, test_metadata)

# Load test data
loaded_vectors, loaded_metadata = load_uploaded_vector_store()

# Verify
assert loaded_vectors.shape == (2, 768)
assert len(loaded_metadata) == 2

print("\nTEST PASSED!")
print("Vectors saved and loaded successfully.")
print("Shape:", loaded_vectors.shape)
print("Metadata records:", len(loaded_metadata))
