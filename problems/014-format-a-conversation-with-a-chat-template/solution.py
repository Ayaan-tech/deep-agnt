def format_chat(messages):
    """The prompt string, ready for the assistant to continue."""
    if getattr(tokenizer,"chat_template",None):
        return tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    lines = [f"{message['role']}: {message['content']}" for message in messages]
    return "\n".join(lines) + "\nassistant: "


def format_for_training(messages):
    """The full conversation including the assistant's reply."""
    if getattr(tokenizer, "chat_template", None):
        return tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=False
        )
    return "\n".join(
        f"{message['role']}: {message['content']}"
        for message in messages
    )
