
def get_source_citations(retrieved_chunks):

    citations = []
    seen_chunks = set()

    for chunk in retrieved_chunks:

        filename = chunk.get(
            "source_filename",
            "Original document"
        )

        page_number = chunk.get("page_number")
        chunk_id = chunk.get("chunk_id")

        # Identify each unique chunk
        source_key = (filename, page_number, chunk_id)

        if source_key in seen_chunks:
            continue

        citations.append({
            "source_filename": filename,
            "page_number": page_number,
            "chunk_id": chunk_id,
            "similarity_score": chunk.get(
                "similarity_score", 0.0
            ),
            "text": chunk.get("text", "")
        })

        seen_chunks.add(source_key)

    return citations
