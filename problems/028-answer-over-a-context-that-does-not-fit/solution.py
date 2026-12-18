NOT_FOUND = "NOT_FOUND"

def _split(context, chunk_chars):
    chunks, current = [], ""
    for paragraph in context.split("\n\n"):
        if not paragraph.strip():
            continue
        candidate = f"{current}\n\n{paragraph}" if current else paragraph
        if current and len(candidate) > chunk_chars:
            chunks.append(current)
            current = paragraph
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks

def _direct(llm,question, context):
    prompt = (
        "Answer the question using ONLY the text below.\n"
        f'If the text does not contain the answer, reply with exactly: "{NOT_FOUND}" '
        "and nothing else.\n\n"
        f"Text:\n{context}\n\n"
        f"Question: {question}\n"
        "Answer:"
    )
    try:
        return str(llm.ask(prompt)).strip()
    except Exception:
        return NOT_FOUND

def _combine(llm,question, partials):
    joined = "\n".join(f"- {p}" for p in partials)
    prompt = (
        "Below are partial answers gathered from different parts of a document.\n"
        "Combine them into one final answer to the question. "
        "If they conflict, prefer the most specific one.\n\n"
        f"Partial answers:\n{joined}\n\n"
        f"Question: {question}\n"
        "Final answer:"
    )
    try:
        return str(llm.ask(prompt)).strip()
    except Exception:
        return partials[0]

def _solve(llm,question,context,max_depth,chunk_chars):
    if len(context) <= chunk_chars or max_depth <= 0:
        return _direct(llm,question,context)
    chunks = _split(context, chunk_chars)
    if len(chunks) <= 1:
        return _direct(llm,question,context)
    partials = []
    for chunk in chunks:
        ans = _solve(llm,question,chunk,max_depth - 1 ,chunk_chars)
        if ans and NOT_FOUND not in ans:
            partials.append(ans)
    if not partials:
        return NOT_FOUND
    if len(partials) == 1:
        return partials[0]
    return _combine(llm,question,partials)


def recursive_answer(llm, question, context, max_depth=2, chunk_chars=1200):
    """Answer a question over a context too large for a single call."""
    ans = _solve(llm,question,context or "",max_depth, chunk_chars)
    if not ans or NOT_FOUND in ans:
        return "I don't know"
    return ans
    
