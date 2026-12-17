from collections import Counter

def consistent_answer(llm, question, samples=5):
    """Ask `samples` times and return the most common normalised answer."""
    answers = []
    for _ in range(samples):
        reply = llm.ask(question)
        answer = reply.strip().lower()
        if answer.endswith("."):
            answer = answer[:-1]
        answers.append(answer)
    return Counter(answers).most_common(1)[0][0]
