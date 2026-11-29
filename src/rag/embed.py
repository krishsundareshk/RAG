"""Embedding calls to Ollama."""
import numpy as np


def embed_texts(texts: list[str], model: str) -> np.ndarray:
    """Return array of shape (len(texts), dims). Batch the calls."""
    # TODO
    raise NotImplementedError
