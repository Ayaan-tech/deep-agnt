def chunk_document(text, chunk_size, overlap):
    """Split text into overlapping word chunks."""
    words = text.split()
    if not words:
        return []
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start: end]))
        if end == len(words):
            break
        start = end - overlap
    return chunks
