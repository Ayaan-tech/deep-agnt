LABELS = ("positive", "negative", "neutral")

def classify(llm, text):
    """Ask the model for a sentiment label: positive, negative, or neutral."""
    prompt = (
        "Classify the sentiment of the text as exactly one of: "
        "positive, negative, neutral.\n"
        "Reply with only that one word, nothing else.\n\n"
        f"Text: {text}\n"
        "Sentiment:"
    )
    try:
        reply = str(llm.ask(prompt)).lower()
    except Exception:
        return "neutral"
    best, best_pos = "neutral",len(reply) + 1
    for label in LABELS:
        pos= reply.find(label)
        if pos != -1 and pos < best_pos:
            best, best_pos = label, pos
    return best

def evaluate(llm, cases, classify):
    """Run every case and report total, correct, accuracy and failures."""
    cases = list(cases)
    correct = 0
    failures = []
    for text, expected in cases:
        try:
            got  = classify(llm,text)
        except Exception as e:
            failures.append((text, expected, f"<error: {e}>"))
            continue
        if str(got).strip().lower() == str(expected).strip().lower():
            correct += 1
        else:
            failures.append((text, expected, got))
    total = len(cases)
    accuracy = round(correct / total, 3) if total else 0.0
    return {"total": total, "correct": correct, "accuracy": accuracy, "failures": failures}
