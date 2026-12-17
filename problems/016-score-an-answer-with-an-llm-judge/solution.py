import re


def judge(llm, question, answer):
    """Score `answer` against `question` from 1 (useless) to 5 (excellent)."""
    prompt = f"""
Grade the answer to the question using this rubric. Return a score from 1 to 5.
1 = Useless: irrelevant, nonsensical, or wholly incorrect.
2 = Poor: mostly incorrect or misses the main point.
3 = Partial: some correct information, but incomplete or unclear.
4 = Good: correct and useful, with only minor omissions.
5 = Excellent: fully correct, relevant, clear, and complete.

Judge the answer's accuracy and relevance to the question. Do not reward
verbosity by itself. Return the score as a digit, optionally with a brief
explanation.

Question: {question}
Answer: {answer}
""".strip()
    reply = llm.ask(prompt)
    match = re.search(r"\d+", reply)
    if match is None:
        return 1
    score = int(match.group())
    return max(1, min(5,score))
