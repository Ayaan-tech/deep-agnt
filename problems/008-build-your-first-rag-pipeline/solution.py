import numpy as np


def answer(question, documents, model, k=3):
    """Chunk, retrieve, build context, and ask the model."""
    chunks = [
        chunk
        for document in documents
        for chunk in chunk_document(document, 40, 10)
    ]

    # Embed the question and chunks in one batch.
    embeddings = np.asarray(embed([question] + chunks), dtype=float)
    query_embedding = embeddings[0]
    chunk_embeddings = embeddings[1:]

    if chunks:
        query_norm = np.linalg.norm(query_embedding)
        chunk_norms = np.linalg.norm(chunk_embeddings, axis=1)
        denominators = query_norm * chunk_norms
        dot_products = chunk_embeddings @ query_embedding

        scores = np.zeros(len(chunks), dtype=float)
        np.divide(
            dot_products,
            denominators,
            out=scores,
            where=denominators != 0,
        )

        ranked_indices = sorted(
            range(len(chunks)),
            key=lambda index: (-float(scores[index]), index),
        )
        selected = [
            chunks[index]
            for index in ranked_indices[:max(0, k)]
        ]
    else:
        selected = []

    context = "\n\n".join(selected)
    prompt = f"Context:\n{context}\n\nQuestion:\n{question}"

    return model.ask(prompt)
