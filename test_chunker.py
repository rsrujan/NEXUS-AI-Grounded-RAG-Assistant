
from src.document_loader import load_pdf
from src.text_chunker import chunk_text


# Step 1: Load the PDF
pdf_path = r"C:\Users\SRUJAN\Music\Downloads\IJRTI2304061.pdf"

pages = load_pdf(pdf_path)

print("PDF loaded successfully!")
print("Total pages:", len(pages))


# Step 2: Convert pages into chunks
chunks = chunk_text(
    pages,
    chunk_size=500,
    overlap=100
)


# Step 3: Display the results
print("\nText chunking completed!")

print("Total chunks:", len(chunks))


# Step 4: Display the first chunk
if chunks:

    print("\nFirst chunk details:")
    print("Chunk ID:", chunks[0]["chunk_id"])
    print("Page Number:", chunks[0]["page_number"])
    print("Text:")
    print(chunks[0]["text"])

else:
    print("No text chunks were generated.")
