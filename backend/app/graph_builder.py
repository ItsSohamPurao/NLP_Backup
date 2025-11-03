from __future__ import annotations
from typing import Dict, List, Tuple, Optional
import json
import numpy as np
import networkx as nx
from networkx.algorithms import community
from .embeddings import EmbeddingModel, EmbeddingConfig, pairwise_dist

DEFAULT_K = 3

class GraphBuilder:
    def __init__(self, concepts: List[Dict]):
        self.concepts = concepts
        self.docs = [c["tutorial"] or c["summary"] for c in concepts]
        self.model = EmbeddingModel(self.docs)

    def _adaptive_k(self, D: np.ndarray, i: int) -> int:
        """Compute adaptive k based on distance distribution for node i"""
        distances = D[i, D[i] > 0]  # Get non-zero distances
        if len(distances) == 0:
            return DEFAULT_K

        # Use mean + std as threshold for adaptive k
        # This ensures we connect to "nearby" nodes based on local density
        mean_dist = np.mean(distances)
        std_dist = np.std(distances)
        threshold = mean_dist - 0.5 * std_dist  # Slightly below mean

        # Count neighbors within threshold
        k_adaptive = np.sum(D[i] < threshold) - 1  # -1 to exclude self

        # Ensure k is between 2 and 10 for good connectivity
        return max(2, min(10, k_adaptive)) if k_adaptive > 0 else DEFAULT_K

    def build(self, metric: str = "euclidean", k: Optional[int] = None) -> Dict:
        """Build graph with adaptive or fixed k-NN"""
        X = self.model.vectors() if metric != "hamming" else self.model.vectors_binary()
        D = pairwise_dist(X, metric)
        n = len(self.concepts)
        G = nx.Graph()

        # Add nodes with initial group from concept ID prefix
        for i, c in enumerate(self.concepts):
            G.add_node(i, id=c["id"], label=c["title"], group=c["id"].split("_")[0])

        # kNN sparsification (adaptive or fixed)
        for i in range(n):
            # Use adaptive k if k is None, otherwise use fixed k
            k_i = self._adaptive_k(D, i) if k is None else k

            order = np.argsort(D[i])
            neighbors = [j for j in order if j != i][:k_i]
            for j in neighbors:
                w = float(D[i, j])
                if G.has_edge(i, j):
                    continue
                G.add_edge(i, j, weight=w)

        # Add community detection
        communities = self._detect_communities(G)

        # Update node groups with community IDs
        for i, comm_id in enumerate(communities):
            G.nodes[i]["community"] = comm_id

        nodes = [{"id": self.concepts[i]["id"],
                 "label": self.concepts[i]["title"],
                 "group": G.nodes[i]["group"],
                 "community": G.nodes[i]["community"]} for i in range(n)]
        edges = [{"from": self.concepts[u]["id"],
                 "to": self.concepts[v]["id"],
                 "weight": float(G[u][v]["weight"])} for u, v in G.edges]

        return {"nodes": nodes, "edges": edges}

    def _detect_communities(self, G: nx.Graph) -> List[int]:
        """Detect communities using Louvain algorithm"""
        try:
            # Use Louvain community detection (best modularity)
            communities_generator = community.greedy_modularity_communities(G, weight='weight')
            communities_list = list(communities_generator)

            # Create mapping: node_id -> community_id
            node_to_community = {}
            for comm_id, comm_nodes in enumerate(communities_list):
                for node in comm_nodes:
                    node_to_community[node] = comm_id

            # Return as ordered list
            return [node_to_community.get(i, 0) for i in range(len(G.nodes))]
        except:
            # Fallback to simple connected components if Louvain fails
            components = list(nx.connected_components(G))
            node_to_component = {}
            for comp_id, comp_nodes in enumerate(components):
                for node in comp_nodes:
                    node_to_component[node] = comp_id
            return [node_to_component.get(i, 0) for i in range(len(G.nodes))]

    def build_3d(self, metric: str = "euclidean", k: Optional[int] = None) -> Dict:
        """Build graph with 3D coordinates from UMAP and adaptive or fixed k-NN."""
        # First build the regular graph with adaptive k
        graph_data = self.build(metric=metric, k=k)

        # Get 3D coordinates from UMAP
        coords_3d = self.model.get_3d_coordinates()

        # Add 3D coordinates to each node
        for i, node in enumerate(graph_data["nodes"]):
            node["x"] = float(coords_3d[i, 0])
            node["y"] = float(coords_3d[i, 1])
            node["z"] = float(coords_3d[i, 2])

        return graph_data

    @staticmethod
    def save(graph: Dict, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(graph, f, ensure_ascii=False, indent=2)
