
import json
from pathlib import Path

import numpy as np


# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Folder where vectors and metadata will be saved
STORE_DIR = BASE_DIR / "vector_store"

# File paths
VECTOR_FILE = STORE_DIR / "embeddings.npy"
METADATA_FILE = STORE_DIR / "metadata.json"


def save_vector_store(embedded_chunks):

    if not embedded_chunks:
        raise ValueError("No embedded chunks were provided.")

    # Create vector_store folder if it does not exist
    STORE_DIR.mkdir(parents=True, exist_ok=True)

    # Extract numerical vectors
    vectors = np.array(
        [chunk["embedding"] for chunk in embedded_chunks],
        dtype=np.float32
    )

    # Check vector dimensions
    if vectors.ndim != 2:
        raise ValueError("Embeddings must form a 2D array.")

    # Extract original text and page information
    metadata = []

    for chunk in embedded_chunks:

        metadata.append({
            "chunk_id": chunk["chunk_id"],
            "page_number": chunk["page_number"],
            "text": chunk["text"]
        })

    # Save vectors
    np.save(VECTOR_FILE, vectors)

    # Save metadata
    with open(METADATA_FILE, "w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=4)

    print("Vector storage saved successfully!")
    print("Total vectors:", len(vectors))
    print("Vector dimensions:", vectors.shape[1])
    print("Saved location:", STORE_DIR)


def load_vector_store():

    # Check whether files exist
    if not VECTOR_FILE.exists() or not METADATA_FILE.exists():
        raise FileNotFoundError(
            "Vector store files not found. Save embeddings first."
        )

    # Load numerical vectors
    vectors = np.load(VECTOR_FILE)

    # Load metadata
    with open(METADATA_FILE, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    # Check whether vectors and metadata match
    if len(vectors) != len(metadata):
        raise ValueError(
            "Number of vectors does not match metadata records."
        )

    print("Vector storage loaded successfully!")
    print("Total vectors:", len(vectors))
    print("Vector dimensions:", vectors.shape[1])

    return vectors, metadata


# ==========================================
# PERSISTENT STORAGE FOR UPLOADED PDFS
# ==========================================

UPLOADED_VECTOR_FILE = STORE_DIR / "uploaded_embeddings.npy"
UPLOADED_METADATA_FILE = STORE_DIR / "uploaded_metadata.json"


def save_uploaded_vector_store(vectors, metadata):

    if len(vectors) == 0:
        raise ValueError("No uploaded document vectors provided.")

    if len(vectors) != len(metadata):
        raise ValueError("Vectors and metadata do not match.")

    vectors = np.asarray(vectors, dtype=np.float32)

    if vectors.ndim != 2:
        raise ValueError("Vectors must be a 2D array.")

    STORE_DIR.mkdir(parents=True, exist_ok=True)

    # Save uploaded document vectors
    np.save(UPLOADED_VECTOR_FILE, vectors)

    # Save uploaded document metadata
    with open(
        UPLOADED_METADATA_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(metadata, file, ensure_ascii=False, indent=4)

    print("Uploaded document storage saved!")
    print("Total vectors:", len(vectors))
    print("Vector dimensions:", vectors.shape[1])


def load_uploaded_vector_store():

    if (
        not UPLOADED_VECTOR_FILE.exists()
        or not UPLOADED_METADATA_FILE.exists()
    ):
        return None, None

    # Load vectors
    vectors = np.load(UPLOADED_VECTOR_FILE)

    # Load metadata
    with open(
        UPLOADED_METADATA_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        metadata = json.load(file)

    if len(vectors) != len(metadata):
        raise ValueError(
            "Uploaded vectors and metadata do not match."
        )

    print("Uploaded vector storage loaded!")
    print("Total vectors:", len(vectors))

    return vectors, metadata


def remove_uploaded_document(filename):

    vectors, metadata = load_uploaded_vector_store()

    if vectors is None:
        return None, None

    # Find chunks that do NOT belong to the selected PDF
    keep_indices = [
        i for i, item in enumerate(metadata)
        if item["source_filename"] != filename
    ]

    # Keep only the remaining document vectors
    remaining_vectors = vectors[keep_indices]

    remaining_metadata = [
        metadata[i] for i in keep_indices
    ]

    # If no documents remain, delete uploaded storage files
    if len(remaining_metadata) == 0:

        if UPLOADED_VECTOR_FILE.exists():
            UPLOADED_VECTOR_FILE.unlink()

        if UPLOADED_METADATA_FILE.exists():
            UPLOADED_METADATA_FILE.unlink()

        print("All uploaded documents removed.")

    else:

        save_uploaded_vector_store(
            remaining_vectors,
            remaining_metadata
        )

    return remaining_vectors, remaining_metadata
