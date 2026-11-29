"""Save/load vectors + chunks, and similarity search."""
import numpy as np


def load_index(index_dir: str) -> tuple[np.ndarray, list[dict]]:
    # TODO
    raise NotImplementedError


def search(query_vec: np.ndarray, vectors: np.ndarray, k: int) -> list[tuple[int, float]]:
    """Return [(chunk_index, score), ...] for the top-k."""
    # TODO
    raise NotImplementedError
