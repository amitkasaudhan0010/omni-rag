import numpy as np


def cosine_similarity(
    a: list[float],
    b: list[float],
) -> float:

    x = np.asarray(a, dtype=np.float64)
    y = np.asarray(b, dtype=np.float64)

    if x.shape != y.shape:
        raise ValueError("Vector dimensions must match")

    denominator = np.linalg.norm(x) * np.linalg.norm(y)

    if denominator == 0:
        return 0.0

    return float(np.dot(x, y) / denominator)