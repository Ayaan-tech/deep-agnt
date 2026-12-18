DONT_KNOW = "I don't know."


def grounded_answer(llm, question, context):
    """Answer only from `context`, or return DONT_KNOW."""
    passages = [c.strip() for c in (context or []) if isinstance(c,str) and c.strip()]
    if not passages or not isinstance(question, str) or not question.strip():
        return DONT_KNOW
    numbered = "\n".join(f"{i}. {p}" for i, p in enumerate(passages, start=1))
    prompt = (
        "Answer the question using ONLY the context below. "
        "Do not use outside knowledge.\n"
        f'If the context does not contain the answer, reply with exactly: "{DONT_KNOW}" '
        "and nothing else.\n\n"
        f"Context:\n{numbered}\n\n"
        f"Question: {question}\n"
        "Answer:"
    )
    try:
        reply = str(llm.ask(prompt)).strip()
    except Exception:
        return DONT_KNOW
    if not reply:
        return DONT_KNOW
    norm = reply.lower().replace("\u2029","")
    if "i dont know" in norm or "i do not know" in norm:
        return DONT_KNOW
    return reply 
