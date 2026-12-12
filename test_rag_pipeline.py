
from src.rag_pipeline import ask_question


query = "What are the applications of Artificial Intelligence?"

print("\nQuestion:", query)

print("\nGenerating answer...\n")

result = ask_question(query)

print("\n========== FINAL ANSWER ==========\n")

print(result["answer"])

print("\n========== SOURCE CITATIONS ==========\n")

for source in result["sources"]:

    print(f"PDF Page: {source['page_number']}")
    print(f"Chunk ID: {source['chunk_id']}")
    print(f"Similarity: {source['similarity_score']:.4f}")

    print("\nRetrieved text:")
    print(source["text"])

    print("\n-----------------------------------")

print("\nRAG pipeline with citations completed!")
