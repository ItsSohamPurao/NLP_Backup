from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

@dataclass
class EmbeddingConfig:
    binary_for_hamming: bool = True

class EmbeddingModel:
    """Lightweight, local TF-IDF embedding with optional binarization for Hamming."""
    def __init__(self, docs: List[str], config: EmbeddingConfig | None = None):
        self.config = config or EmbeddingConfig()
        self.vectorizer = TfidfVectorizer(ngram_range=(1,2), min_df=1)
        self.matrix = self.vectorizer.fit_transform(docs).astype(np.float32)

    def vectors(self) -> np.ndarray:
        return self.matrix.toarray()

    def vectors_binary(self) -> np.ndarray:
        arr = self.vectors()
        return (arr > 0).astype(np.uint8)


def euclidean(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.linalg.norm(a - b))

def manhattan(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.abs(a - b).sum())

def hamming(a: np.ndarray, b: np.ndarray) -> float:
    # normalized proportion of differing bits
    return float((a != b).mean())


def pairwise_dist(X: np.ndarray, metric: str) -> np.ndarray:
    n = X.shape[0]
    D = np.zeros((n, n), dtype=np.float32)
    for i in range(n):
        for j in range(i+1, n):
            if metric == "euclidean": d = euclidean(X[i], X[j])
            elif metric == "manhattan": d = manhattan(X[i], X[j])
            elif metric == "hamming": d = hamming(X[i], X[j])
            else: raise ValueError("unknown metric")
            D[i, j] = D[j, i] = d
    # normalize to [0,1]
    if D.max() > 0: D = D / D.max()
    return D
