CONCEPT = {
    "id": "applications_information_retrieval",
    "title": "Information Retrieval",
    "summary": "Finding relevant documents or passages based on user queries.",
    "tutorial": """
    <h2>Information Retrieval</h2>
    <p>Information Retrieval (IR) involves finding relevant documents from large collections based on user queries. Search engines like Google are prime examples. Key techniques include inverted indexing, TF-IDF weighting, and ranking algorithms (e.g., BM25, PageRank).</p>
    <p>Modern IR systems use neural embeddings and semantic matching to improve relevance beyond keyword matching, addressing vocabulary mismatch and understanding query intent.</p>
    """,
    "code": {
        "python": '''
# Simple TF-IDF based document retrieval
from collections import Counter
import math

# Sample document collection
docs = ["cat and dog", "dog and bird", "cat meow"]

def compute_tf(text: str) -> dict:
    words = text.lower().split()
    word_count = len(words)
    return {w: words.count(w) / word_count for w in set(words)}

def simple_search(query: str, documents: list) -> list:
    query_terms = set(query.lower().split())
    scores = []
    for i, doc in enumerate(documents):
        doc_terms = set(doc.lower().split())
        overlap = len(query_terms & doc_terms)
        scores.append((i, overlap))
    return sorted(scores, key=lambda x: x[1], reverse=True)

if __name__ == "__main__":
    query = "cat dog"
    results = simple_search(query, docs)
    print(f"Query: '{query}'")
    for doc_id, score in results:
        print(f"  Doc {doc_id}: '{docs[doc_id]}' (score={score})")
'''
    },
    "demo": {
        "inputs": {"query": "cat dog"},
        "run": "simple_search(query, docs)"
    }
}
