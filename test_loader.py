print("Program started!")

from src.document_loader import load_pdf

print("Loader imported!")

pdf_path = r"C:\Users\SRUJAN\Music\Downloads\IJRTI2304061.pdf"

print("Loading PDF...")

result = load_pdf(pdf_path)

print("PDF loaded!")
print("Total pages:", len(result))

if result:
    print("First page content:")
    print(result[0]["text"][:500])
else:
    print("No text extracted!")