
def precision_at_k(retrieved_ids, relevant_ids, k):

    retrieved = retrieved_ids[:k]

    if not retrieved:
        return 0.0

    relevant_count = sum(
        1 for doc_id in retrieved
        if doc_id in relevant_ids
    )

    return relevant_count / len(retrieved)


def recall_at_k(retrieved_ids, relevant_ids, k):

    if not relevant_ids:
        return 0.0

    retrieved = retrieved_ids[:k]

    relevant_count = sum(
        1 for doc_id in retrieved
        if doc_id in relevant_ids
    )

    return relevant_count / len(relevant_ids)


def reciprocal_rank(retrieved_ids, relevant_ids):

    for rank, doc_id in enumerate(retrieved_ids, start=1):

        if doc_id in relevant_ids:
            return 1 / rank

    return 0.0


# --------------------------------
# SAMPLE EVALUATION DATA
# --------------------------------

# Relevant chunks expected for the question
relevant_ids = {101, 103}

# Chunks retrieved by NEXUS AI, in ranking order
retrieved_ids = [101, 102, 103, 104, 105]

# Calculate evaluation metrics
precision = precision_at_k(
    retrieved_ids, relevant_ids, 3
)

recall = recall_at_k(
    retrieved_ids, relevant_ids, 3
)

mrr = reciprocal_rank(
    retrieved_ids, relevant_ids
)


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

print("\nNEXUS AI RETRIEVAL EVALUATION")

print("------------------------------")

print(f"Precision@3: {precision:.4f}")

print(f"Recall@3:    {recall:.4f}")

print(f"MRR:         {mrr:.4f}")

print("------------------------------")

# Verify expected results
assert precision == 2 / 3
assert recall == 1.0
assert mrr == 1.0

print("\nEVALUATION TEST PASSED!")
