from __future__ import annotations
from typing import Dict, List, Tuple, Optional
import json
import numpy as np
import networkx as nx
from networkx.algorithms import community
from .embeddings import EmbeddingModel, EmbeddingConfig, pairwise_dist
from .taxonomy import get_hierarchical_edges, get_all_virtual_nodes, get_node_label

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

        # Get dominant topics for each concept
        dominant_topics = self.model.get_dominant_topics()

        # Add nodes with initial group from concept ID prefix
        for i, c in enumerate(self.concepts):
            G.add_node(i, id=c["id"], label=c["title"], group=c["id"].split("_")[0], topic=int(dominant_topics[i]))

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

        # Create node ID to index mapping for hierarchical edges
        concept_id_to_idx = {c["id"]: i for i, c in enumerate(self.concepts)}

        # Add hierarchical edges from taxonomy
        hierarchical_edges = get_hierarchical_edges()
        virtual_nodes = get_all_virtual_nodes()

        # Track which virtual nodes are actually used
        used_virtual_nodes = set()

        for parent_id, child_id in hierarchical_edges:
            # Check if both nodes exist or are virtual
            parent_idx = concept_id_to_idx.get(parent_id)
            child_idx = concept_id_to_idx.get(child_id)

            # Track virtual nodes
            if parent_id in virtual_nodes:
                used_virtual_nodes.add(parent_id)
            if child_id in virtual_nodes:
                used_virtual_nodes.add(child_id)

            # Skip edges to/from non-existent concepts (but keep virtual nodes)
            if parent_id not in virtual_nodes and parent_idx is None:
                continue
            if child_id not in virtual_nodes and child_idx is None:
                continue

        # Build node list
        nodes = [{"id": self.concepts[i]["id"],
                 "label": self.concepts[i]["title"],
                 "group": G.nodes[i]["group"],
                 "community": G.nodes[i]["community"],
                 "topic": G.nodes[i]["topic"],
                 "virtual": False} for i in range(n)]

        # Add virtual nodes
        for vnode_id in used_virtual_nodes:
            nodes.append({
                "id": vnode_id,
                "label": get_node_label(vnode_id),
                "group": "virtual",
                "community": -1,
                "topic": -1,
                "virtual": True
            })

        # Build edge list (semantic edges)
        edges = [{"from": self.concepts[u]["id"],
                 "to": self.concepts[v]["id"],
                 "weight": float(G[u][v]["weight"]),
                 "type": "semantic"} for u, v in G.edges]

        # Add hierarchical edges
        for parent_id, child_id in hierarchical_edges:
            # Skip if either node doesn't exist (unless it's a virtual node)
            if parent_id not in virtual_nodes and parent_id not in concept_id_to_idx:
                continue
            if child_id not in virtual_nodes and child_id not in concept_id_to_idx:
                continue

            edges.append({
                "from": parent_id,
                "to": child_id,
                "weight": 0.5,  # Fixed weight for hierarchical edges
                "type": "hierarchical"
            })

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
        coord_idx = 0
        for node in graph_data["nodes"]:
            if not node.get("virtual", False):
                # Only assign coordinates to non-virtual nodes
                node["x"] = float(coords_3d[coord_idx, 0])
                node["y"] = float(coords_3d[coord_idx, 1])
                node["z"] = float(coords_3d[coord_idx, 2])
                coord_idx += 1
            else:
                # Virtual nodes get default coordinates
                node["x"] = 0.0
                node["y"] = 0.0
                node["z"] = 0.0

        return graph_data

    @staticmethod
    def save(graph: Dict, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(graph, f, ensure_ascii=False, indent=2)
