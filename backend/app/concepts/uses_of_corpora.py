CONCEPT = {
    "id": "uses_of_corpora",
    "title": "Uses of Corpora",
    "summary": "Applications of linguistic corpora in NLP research and development.",
    "tutorial": """
    <h2>Uses of Corpora</h2>
    <p>Corpora serve multiple purposes: (1) <strong>Training</strong>—building statistical models and machine learning systems, (2) <strong>Evaluation</strong>—benchmarking NLP systems, (3) <strong>Linguistic research</strong>—studying language patterns and usage, (4) <strong>Lexicography</strong>—creating dictionaries and word lists.</p>
    <p>Annotated corpora (with POS tags, parse trees, named entities) enable supervised learning. Large unannotated corpora power language models and embeddings.</p>
    """,
    "code": {
        "python": '''
# Example: Using a corpus for word frequency analysis
from collections import Counter

def analyze_corpus(corpus_text: str) -> dict:
    words = corpus_text.lower().split()

    return {
        "total_words": len(words),
        "unique_words": len(set(words)),
        "vocabulary_richness": len(set(words)) / len(words),
        "most_common": Counter(words).most_common(3)
    }

if __name__ == "__main__":
    sample_corpus = """
    The cat sat on the mat. The dog sat on the log.
    The cat and the dog are friends.
    """

    analysis = analyze_corpus(sample_corpus)
    print("Corpus Analysis:")
    for key, value in analysis.items():
        print(f"  {key}: {value}")
'''
    },
    "demo": {
        "inputs": {"corpus": "The cat sat on the mat. The dog sat on the log."},
        "run": "analyze_corpus(corpus)"
    }
}
