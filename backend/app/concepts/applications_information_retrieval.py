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
import nltk
from nltk import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

# Sample document collection
docs = [
    "Natural language processing is a subfield of artificial intelligence",
    "Machine learning algorithms learn patterns from data",
    "Deep learning uses neural networks with multiple layers",
    "Information retrieval finds relevant documents for queries",
    "Text mining extracts useful information from text data"
]

def keyword_search(query: str, documents: list) -> dict:
    """Simple keyword-based search using NLTK tokenization"""
    query_terms = set([t.lower() for t in word_tokenize(query)])
    scores = []

    for i, doc in enumerate(documents):
        doc_terms = set([t.lower() for t in word_tokenize(doc)])
        overlap = len(query_terms & doc_terms)
        scores.append({
            "doc_id": i,
            "document": doc,
            "keyword_matches": overlap,
            "matching_terms": list(query_terms & doc_terms)
        })

    scores.sort(key=lambda x: x["keyword_matches"], reverse=True)
    return {
        "query": query,
        "total_docs": len(documents),
        "results": scores[:3]
    }

def tfidf_search(query: str, documents: list = None) -> dict:
    """TF-IDF based document retrieval with cosine similarity"""
    if documents is None:
        documents = docs

    # Fit TF-IDF vectorizer
    vectorizer = TfidfVectorizer(tokenizer=word_tokenize, lowercase=True)
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Transform query
    query_vector = vectorizer.transform([query])

    # Calculate cosine similarity
    similarities = cosine_similarity(query_vector, tfidf_matrix).flatten()

    # Rank documents
    ranked_indices = np.argsort(similarities)[::-1]

    results = []
    for i in ranked_indices[:3]:
        if similarities[i] > 0:
            results.append({
                "doc_id": int(i),
                "document": documents[i],
                "tfidf_score": float(similarities[i]),
                "relevance": "high" if similarities[i] > 0.5 else "medium" if similarities[i] > 0.2 else "low"
            })

    return {
        "query": query,
        "method": "TF-IDF with cosine similarity",
        "total_docs": len(documents),
        "results": results
    }

if __name__ == "__main__":
    print("Information Retrieval Demo\\n")
    print("="*60)

    # Test query
    test_query = "machine learning neural networks"

    print(f"Query: '{test_query}'\\n")

    # Keyword-based search
    print("1. Keyword-based Search:")
    keyword_results = keyword_search(test_query, docs)
    for result in keyword_results["results"]:
        print(f"   Doc {result['doc_id']} (matches: {result['keyword_matches']})")
        print(f"   {result['document']}")
        print(f"   Matching terms: {result['matching_terms']}\\n")

    # TF-IDF search
    print("\\n2. TF-IDF Search:")
    tfidf_results = tfidf_search(test_query, docs)
    for result in tfidf_results["results"]:
        print(f"   Doc {result['doc_id']} (score: {result['tfidf_score']:.4f}, relevance: {result['relevance']})")
        print(f"   {result['document']}\\n")

    # User input
    print("="*60)
    user_query = input("\\nEnter your search query: ")
    user_results = tfidf_search(user_query, docs)
    print(f"\\nTop results for '{user_query}':")
    for result in user_results["results"]:
        print(f"  [{result['doc_id']}] {result['document']}")
        print(f"      Score: {result['tfidf_score']:.4f}\\n")
'''
    },
    "demo": {
        "inputs": {"query": "machine learning neural networks"},
        "run": "tfidf_search(query, docs)"
    }
}
