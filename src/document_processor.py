
import os
import tempfile
import numpy as np

from src.document_loader import load_pdf
from src.text_chunker import chunk_text
from src.embedding import generate_embeddings


def process_uploaded_pdfs(uploaded_files):

    if not uploaded_files:
        raise ValueError("Please upload at least one PDF.")

    all_chunks = []
    document_info = []

    # Process each uploaded PDF
    for uploaded_file in uploaded_files:

        filename = uploaded_file.name

        if not filename.lower().endswith(".pdf"):
            raise ValueError(f"{filename} is not a PDF file.")

        # Temporarily save the uploaded PDF
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                suffix=".pdf",
                delete=False
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            # Extract text from PDF
            pages = load_pdf(temp_path)

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

        if not any(page["text"].strip() for page in pages):
            raise ValueError(
                f"No readable text found in {filename}."
            )

        # Split extracted text into chunks
        chunks = chunk_text(pages)

        # Attach original filename to every chunk
        for chunk in chunks:
            chunk["source_filename"] = filename

        all_chunks.extend(chunks)

        document_info.append({
            "filename": filename,
            "pages": len(pages),
            "chunks": len(chunks)
        })

    # Assign unique chunk IDs across all PDFs
    for index, chunk in enumerate(all_chunks, start=1):
        chunk["chunk_id"] = index

    # Generate embeddings for all document chunks
    embedded_chunks = generate_embeddings(all_chunks)

    # Create the combined vector matrix
    vectors = np.array(
        [chunk["embedding"] for chunk in embedded_chunks],
        dtype=np.float32
    )

    # Store document information alongside vectors
    metadata = []

    for chunk in embedded_chunks:

        metadata.append({
            "chunk_id": chunk["chunk_id"],
            "page_number": chunk["page_number"],
            "source_filename": chunk["source_filename"],
            "text": chunk["text"]
        })

    return vectors, metadata, document_info
