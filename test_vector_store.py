
from src.document_loader import load_pdf
from src.text_chunker import chunk_text
from src.embedding import generate_embeddings
from src.vector_store import save_vector_store, load_vector_store


# Step 1: Load PDF
pdf_path = r"C:\Users\SRUJAN\Music\Downloads\IJRTI2304061.pdf"

pages = load_pdf(pdf_path)

print("PDF pages loaded:", len(pages))


# Step 2: Create chunks
chunks = chunk_text(
    pages,
    chunk_size=500,
    overlap=100
)

print("Total chunks:", len(chunks))


# Step 3: Generate embeddings
print("\nGenerating embeddings...")

embedded_chunks = generate_embeddings(chunks)

print("Embeddings generated:", len(embedded_chunks))


# Step 4: Save embeddings and metadata
print("\nSaving vector storage...")

save_vector_store(embedded_chunks)


# Step 5: Load saved vector storage
print("\nTesting vector storage loading...")

vectors, metadata = load_vector_store()


# Step 6: Display first stored record
print("\nFirst stored record:")

print("Chunk ID:", metadata[0]["chunk_id"])
print("Page Number:", metadata[0]["page_number"])
print("Text:", metadata[0]["text"][:150])

print("\nProject test completed successfully!")
