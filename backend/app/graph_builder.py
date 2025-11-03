from __future__ import annotations
from typing import Dict, List, Tuple
import json
import numpy as np
import networkx as nx
from .embeddings import EmbeddingModel, EmbeddingConfig, pairwise_dist

DEFAULT_K = 3

class GraphBuilder:
    def __init__(self, concepts: List[Dict]):
        self.concepts = concepts
        self.docs = [c["tutorial"] or c["summary"] for c in concepts]
        self.model = EmbeddingModel(self.docs)

    def build(self, metric: str = "euclidean", k: int = DEFAULT_K) -> Dict:
        X = self.model.vectors() if metric != "hamming" else self.model.vectors_binary()
        D = pairwise_dist(X, metric)
        n = len(self.concepts)
        G = nx.Graph()
        for i, c in enumerate(self.concepts):
            G.add_node(i, id=c["id"], label=c["title"], group=c["id"].split("_")[0])
        # kNN sparsification
        for i in range(n):
            order = np.argsort(D[i])
            neighbors = [j for j in order if j != i][:k]
            for j in neighbors:
                w = float(D[i, j])
                if G.has_edge(i, j):
                    continue
                G.add_edge(i, j, weight=w)
        nodes = [{"id": self.concepts[i]["id"], "label": self.concepts[i]["title"], "group": G.nodes[i]["group"]} for i in range(n)]
        edges = [{"from": self.concepts[u]["id"], "to": self.concepts[v]["id"], "weight": float(G[u][v]["weight"])} for u, v in G.edges]
        return {"nodes": nodes, "edges": edges}

    @staticmethod
    def save(graph: Dict, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(graph, f, ensure_ascii=False, indent=2)
