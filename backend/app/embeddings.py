from __future__ import annotations
# Embeddings module for NLP processing with vector representations
from dataclasses import dataclass
from typing import List, Dict, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
try:
    from umap import UMAP
    UMAP_AVAILABLE = True
except ImportError:
    UMAP_AVAILABLE = False

@dataclass
class EmbeddingConfig:
    binary_for_hamming: bool = True
    umap_n_components: int = 3
    umap_n_neighbors: int = 15
    umap_min_dist: float = 0.1
    n_topics: int = 10  # Number of LDA topics

class EmbeddingModel:
    """Lightweight, local TF-IDF embedding with optional binarization for Hamming, UMAP 3D projection, and LDA topic modeling."""
    def __init__(self, docs: List[str], config: EmbeddingConfig | None = None):
        self.config = config or EmbeddingConfig()
        self.vectorizer = TfidfVectorizer(ngram_range=(1,2), min_df=1)
        self.matrix = self.vectorizer.fit_transform(docs).astype(np.float32)
        self._coords_3d_cache = None
        self._lda_model = None
        self._topics_cache = None
        self._dominant_topics_cache = None

    def vectors(self) -> np.ndarray:
        return self.matrix.toarray()

    def vectors_binary(self) -> np.ndarray:
        arr = self.vectors()
        return (arr > 0).astype(np.uint8)

    def get_3d_coordinates(self) -> np.ndarray:
        """Generate 3D coordinates using UMAP dimensionality reduction."""
        if self._coords_3d_cache is not None:
            return self._coords_3d_cache

        if not UMAP_AVAILABLE:
            raise RuntimeError("UMAP is not installed. Install with: pip install umap-learn")

        vectors = self.vectors()
        reducer = UMAP(
            n_components=self.config.umap_n_components,
            n_neighbors=self.config.umap_n_neighbors,
            min_dist=self.config.umap_min_dist,
            random_state=42
        )
        self._coords_3d_cache = reducer.fit_transform(vectors)
        return self._coords_3d_cache

    def get_topic_distribution(self) -> np.ndarray:
        """
        Compute topic distribution for each document using LDA.
        Returns: (n_docs, n_topics) array where each row sums to 1.0
        """
        if self._topics_cache is not None:
            return self._topics_cache

        # Fit LDA on TF-IDF matrix
        self._lda_model = LatentDirichletAllocation(
            n_components=self.config.n_topics,
            random_state=42,
            max_iter=10
        )
        self._topics_cache = self._lda_model.fit_transform(self.matrix)
        return self._topics_cache

    def get_dominant_topics(self) -> np.ndarray:
        """
        Get the dominant topic ID for each document.
        Returns: (n_docs,) array of topic IDs (0 to n_topics-1)
        """
        if self._dominant_topics_cache is not None:
            return self._dominant_topics_cache

        topic_dist = self.get_topic_distribution()
        self._dominant_topics_cache = np.argmax(topic_dist, axis=1)
        return self._dominant_topics_cache


def euclidean(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.linalg.norm(a - b))

def manhattan(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.abs(a - b).sum())

def hamming(a: np.ndarray, b: np.ndarray) -> float:
    # normalized proportion of differing bits
    return float((a != b).mean())

def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Cosine distance (1 - cosine_similarity). Better for text/TF-IDF vectors."""
    # Avoid division by zero
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 1.0
    similarity = np.dot(a, b) / (norm_a * norm_b)
    # Convert similarity to distance: closer to 0 = more similar
    return float(1.0 - similarity)


def pairwise_dist(X: np.ndarray, metric: str) -> np.ndarray:
    n = X.shape[0]
    D = np.zeros((n, n), dtype=np.float32)
    for i in range(n):
        for j in range(i+1, n):
            if metric == "euclidean": d = euclidean(X[i], X[j])
            elif metric == "manhattan": d = manhattan(X[i], X[j])
            elif metric == "hamming": d = hamming(X[i], X[j])
            elif metric == "cosine": d = cosine(X[i], X[j])
            else: raise ValueError("unknown metric")
            D[i, j] = D[j, i] = d
    # normalize to [0,1]
    if D.max() > 0: D = D / D.max()
    return D
