
import os
import re
import time
import numpy as np

from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.config import get_gemini_api_key


load_dotenv()

MODEL_NAME = "gemini-embedding-001"
EMBEDDING_DIMENSION = 768
BATCH_SIZE = 16

MAX_RETRIES = 4
REQUEST_DELAY = 2


def embed_with_retry(client, contents, task_type):

    for attempt in range(MAX_RETRIES):

        try:
            response = client.models.embed_content(
                model=MODEL_NAME,
                contents=contents,
                config=types.EmbedContentConfig(
                    task_type=task_type,
                    output_dimensionality=EMBEDDING_DIMENSION
                )
            )

            return response

        except Exception as error:

            error_message = str(error)

            is_rate_limit = (
                "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            )

            if not is_rate_limit:
                raise

            if attempt == MAX_RETRIES - 1:
                raise RuntimeError(
                    "Gemini embedding quota is still unavailable. "
                    "Please check your API usage and limits."
                ) from error

            # Read Gemini's suggested retry delay, if available.
            match = re.search(
                r"retryDelay['\"]?\s*:\s*['\"](\d+)s",
                error_message
            )

            if match:
                wait_time = int(match.group(1)) + 5
            else:
                wait_time = 10 * (2 ** attempt)

            print(
                f"Gemini rate limit reached. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)


def normalize_vector(values):

    vector = np.array(values, dtype=np.float32)

    norm = np.linalg.norm(vector)

    if norm > 0:
        vector = vector / norm

    return vector


def generate_embeddings(chunks):

    api_key = get_gemini_api_key()

    if not chunks:
        return []

    client = genai.Client(api_key=api_key)

    texts = [chunk["text"] for chunk in chunks]

    embedded_chunks = []

    for start in range(0, len(texts), BATCH_SIZE):

        batch_texts = texts[start:start + BATCH_SIZE]

        print(
            f"Generating embeddings: "
            f"{start + 1} to {start + len(batch_texts)} "
            f"of {len(texts)} chunks"
        )

        response = embed_with_retry(
            client,
            batch_texts,
            "RETRIEVAL_DOCUMENT"
        )

        if len(response.embeddings) != len(batch_texts):
            raise RuntimeError(
                "Embedding count does not match input count"
            )

        for chunk, embedding in zip(
            chunks[start:start + BATCH_SIZE],
            response.embeddings
        ):

            vector = normalize_vector(embedding.values)

            chunk_with_embedding = chunk.copy()
            chunk_with_embedding["embedding"] = vector.tolist()

            embedded_chunks.append(chunk_with_embedding)

        # Avoid sending requests too quickly.
        if start + BATCH_SIZE < len(texts):
            time.sleep(REQUEST_DELAY)

    print("Embedding generation completed!")

    return embedded_chunks


def generate_query_embedding(query):

    api_key = get_gemini_api_key()

    client = genai.Client(api_key=api_key)

    response = embed_with_retry(
        client,
        query,
        "RETRIEVAL_QUERY"
    )

    vector = normalize_vector(response.embeddings[0].values)

    return vector
