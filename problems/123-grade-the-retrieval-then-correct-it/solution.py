def decide(scores, upper=0.5, lower=-0.5):
    """"correct", "incorrect" or "ambiguous" for the documents' scores."""
    if not scores:
        return "incorrect"
    if any(score > upper for score in scores):
        return "correct"
    if all(score < lower for score in scores):
        return "incorrect"
    return "ambiguous"

def corrective_rag(question, docs, grade, search, upper=0.5, lower=-0.5, keep=0.0):
    """{"action", "query", "knowledge"} for what retrieval returned."""
    document_scores = [grade(question,doc) for doc in docs]
    action = decide(document_scores, upper=upper, lower=lower)
    knowledge = []
    seen = set()
    def add_refined_passages(passages):
        for passage in passages:
            for strip in split_strips(passage):
                strip_score = grade(question, strip)
                if strip_score > keep and strip not in seen:
                    knowledge.append(strip)
                    seen.add(strip)
    query = None
    if action in ("correct", "ambiguous"):
        add_refined_passages(docs)
    if action in ("incorrect","ambiguous"):
        query = rewrite_query(question)
        web_passages = search(query)
        add_refined_passages(web_passages)
    return {
        "action":action,
        "query": query,
        "knowledge": knowledge
    }
