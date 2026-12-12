
import pymupdf


def load_pdf(file_path):

    document = pymupdf.open(file_path)

    extracted_pages = []

    for page_number, page in enumerate(document):

        text = page.get_text()

        extracted_pages.append({
            "page_number": page_number + 1,
            "text": text
        })

    document.close()

    return extracted_pages
