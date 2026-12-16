import numpy as np


def top_k_search(query, documents, k):
    """Return the k most similar documents as [(index, score), ...], best first."""
    if k <= 0:
        return []
    scores = cosine_similarity(query, documents)
    ordered_indices = sorted(
        range(len(scores)),
        key=lambda index: (-scores[index], index)
    )
    return [
        (index, float(scores[index]))
        for index in ordered_indices[:k]
    ]
