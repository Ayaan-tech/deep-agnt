TOOLS = {
    "search": "Look up facts in the company knowledge base.",
    "calculate": "Do arithmetic and numeric conversions.",
    "weather": "Get the current weather for a city.",
}
DEFAULT_TOOL = "search"

def route(llm, question):
    """Return the name of the tool that should answer this question."""
    if not isinstance(question,str) or not question.strip():
        return DEFAULT_TOOL
    tool_lines = "\n".join(f"- {name}: {desc}" for name, desc in TOOLS.items())
    prompt = (
        "You route user questions to exactly one tool.\n"
        f"Tools:\n{tool_lines}\n\n"
        "Reply with only the tool name, nothing else.\n\n"
        f"Question: {question}\n"
        "Tool:"
    )
    try:
        reply = str(llm.ask(prompt))
    except Exception:
        return DEFAULT_TOOL
    text = reply.lower()
    best,best_pos = None, len(text) + 1
    for name in TOOLS:
        pos=  text.find(name)
        if pos != -1 and pos < best_pos:
            best, best_pos = name, pos
    return best if best else DEFAULT_TOOL
