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
import nltk
from nltk import word_tokenize, FreqDist
from nltk.corpus import brown
from collections import Counter

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

try:
    nltk.data.find('corpora/brown')
except LookupError:
    nltk.download('brown', quiet=True)

def analyze_corpus(corpus_text: str) -> dict:
    """Comprehensive corpus analysis using NLTK"""
    words = word_tokenize(corpus_text.lower())
    words = [w for w in words if w.isalpha()]

    freq_dist = FreqDist(words)

    return {
        "total_words": len(words),
        "unique_words": len(set(words)),
        "vocabulary_richness": round(len(set(words)) / len(words), 3) if words else 0,
        "most_common_5": dict(freq_dist.most_common(5)),
        "hapax_legomena": len([w for w in freq_dist if freq_dist[w] == 1])
    }

def brown_corpus_stats(category: str = None):
    """Get statistics from Brown corpus"""
    if category and category in brown.categories():
        words = brown.words(categories=[category])
        cat_name = category
    else:
        words = brown.words()
        cat_name = "all"

    freq_dist = FreqDist(w.lower() for w in words if w.isalpha())

    return {
        "category": cat_name,
        "total_words": len(words),
        "unique_words": len(freq_dist),
        "top_10_words": dict(freq_dist.most_common(10)),
        "vocabulary_size": len(set(w.lower() for w in words))
    }

if __name__ == "__main__":
    sample_corpus = """
    The cat sat on the mat. The dog sat on the log.
    The cat and the dog are friends.
    """

    print("Corpus Analysis with NLTK\\n")
    analysis = analyze_corpus(sample_corpus)
    print("Custom Corpus Analysis:")
    for key, value in analysis.items():
        print(f"  {key}: {value}")

    # Brown corpus example
    print("\\n" + "="*60)
    brown_stats = brown_corpus_stats("news")
    print(f"\\nBrown Corpus ({brown_stats['category']}):")
    print(f"  Total words: {brown_stats['total_words']:,}")
    print(f"  Unique words: {brown_stats['unique_words']:,}")
    print(f"  Top 5 words: {dict(list(brown_stats['top_10_words'].items())[:5])}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text to analyze: ")
    user_analysis = analyze_corpus(user_text)
    print("\\nAnalysis Results:")
    for key, value in user_analysis.items():
        print(f"  {key}: {value}")
'''
    },
    "demo": {
        "inputs": {"corpus_text": "The cat sat on the mat. The dog sat on the log. The cat and dog are friends."},
        "run": "analyze_corpus(corpus_text)"
    }
}
