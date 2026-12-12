
from src.document_loader import load_pdf
from src.text_chunker import chunk_text
from src.embedding import generate_embeddings


# Step 1: Load PDF
pdf_path = r"C:\Users\SRUJAN\Music\Downloads\IJRTI2304061.pdf"

pages = load_pdf(pdf_path)

print("PDF pages loaded:", len(pages))


# Step 2: Generate chunks
chunks = chunk_text(
    pages,
    chunk_size=500,
    overlap=100
)

print("Total chunks:", len(chunks))


# Step 3: Generate embeddings
print("\nGenerating embeddings...")

embedded_chunks = generate_embeddings(chunks)


# Step 4: Display results
print("\nEmbedding generation completed!")

print("Total embedded chunks:", len(embedded_chunks))

if embedded_chunks:

    first_chunk = embedded_chunks[0]

    print("\nFirst embedding details:")
    print("Chunk ID:", first_chunk["chunk_id"])
    print("Page Number:", first_chunk["page_number"])

    print(
        "Vector dimensions:",
        len(first_chunk["embedding"])
    )

    print(
        "First 10 vector values:",
        first_chunk["embedding"][:10]
    )
