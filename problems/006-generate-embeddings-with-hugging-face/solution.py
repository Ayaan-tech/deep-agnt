import numpy as np
import torch


def embed(sentences, tokenizer, model):
    """Return normalized sentence embeddings, shape (n, d), as a NumPy array."""
    batch = tokenizer(
        sentences,
        padding=True,
        truncation=True,
        return_tensors="pt",
    )

    with torch.no_grad():
        outputs = model(**batch)
        token_embeddings = outputs.last_hidden_state

        # Expand the mask so it can be applied to every vector dimension.
        mask = batch["attention_mask"].unsqueeze(-1).to(token_embeddings.dtype)

        # Average only real tokens, using 1 as a safe denominator if a row is empty.
        summed_embeddings = (token_embeddings * mask).sum(dim=1)
        token_counts = mask.sum(dim=1).clamp(min=1)
        sentence_embeddings = summed_embeddings / token_counts

        normalized_embeddings = torch.nn.functional.normalize(
            sentence_embeddings,
            p=2,
            dim=1,
        )

    return normalized_embeddings.cpu().numpy()
