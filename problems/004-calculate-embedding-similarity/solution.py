import numpy as np


def cosine_similarity(query, documents):
    """Cosine similarity between a query vector and each document vector."""
    query = np.asarray(query)
    documents = np.asarray(documents)
    dot_products = documents @ query
    document_norm = np.linalg.norm(documents, axis=1)
    query_norm = np.linalg.norm(query)
    denominators = query_norm * document_norm
    similarities = np.zeros(len(documents), dtype=float)
    np.divide(
        dot_products,
        denominators,
        out=similarities,
        where=denominators != 0
    )
    return similarities
