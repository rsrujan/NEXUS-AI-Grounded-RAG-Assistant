
from src.citations import get_source_citations

test_chunks = [
    {
        "source_filename": "AI.pdf",
        "page_number": 2,
        "chunk_id": 10,
        "similarity_score": 0.95,
        "text": "AI is used in healthcare."
    },
    {
        "source_filename": "AI.pdf",
        "page_number": 2,
        "chunk_id": 11,
        "similarity_score": 0.90,
        "text": "AI is used in education."
    },
    {
        "source_filename": "AI.pdf",
        "page_number": 2,
        "chunk_id": 10,
        "similarity_score": 0.95,
        "text": "AI is used in healthcare."
    }
]

citations = get_source_citations(test_chunks)

print("\nCITATION RESULTS")

for citation in citations:
    print(citation)

assert len(citations) == 2
assert citations[0]["chunk_id"] == 10
assert citations[1]["chunk_id"] == 11

print("\nCITATION TEST PASSED!")
