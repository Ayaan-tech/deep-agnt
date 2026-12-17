def count_tokens(text):
    """Number of tokens, excluding any special tokens."""
    token_ids = tokenizer.encode(text, add_special_tokens=False)
    return len(token_ids)


def roundtrip(text):
    """Encode then decode, returning the original text."""
    token_ids = tokenizer.encode(text,add_special_tokens=False)
    return tokenizer.decode(
        token_ids,
        skip_special_tokens=True,
        clean_up_tokenization_spaces=False
    )


def token_strings(text):
    """The individual tokens, in order, as strings."""
    token_ids = tokenizer.encode(text, add_special_tokens=False)
    return tokenizer.convert_ids_to_tokens(token_ids)
