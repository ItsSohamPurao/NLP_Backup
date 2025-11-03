CONCEPT = {
    "id": "ngrams",
    "title": "N-grams",
    "summary": "Contiguous sequences of n items from text for language modeling.",
    "tutorial": """
    <h2>N-grams</h2>
    <p>N-grams are contiguous sequences of n tokens. Unigrams (1-gram) are single words, bigrams (2-gram) are word pairs, trigrams (3-gram) are triplets. N-grams capture local context and word co-occurrence patterns.</p>
    <p>Applications include language modeling (predicting next word), text generation, and spell checking. Higher-order n-grams capture more context but suffer from data sparsity.</p>
    """,
    "code": {
        "python": """
def generate_ngrams(text: str, n: int = 2) -> list:
    words = text.split()
    ngrams = []

    for i in range(len(words) - n + 1):
        ngram = tuple(words[i:i+n])
        ngrams.append(ngram)

    return ngrams

def ngram_frequency(text: str, n: int = 2) -> dict:
    from collections import Counter
    ngrams = generate_ngrams(text, n)
    return dict(Counter(ngrams))

if __name__ == "__main__":
    text = "the cat sat on the mat"

    print("Unigrams:", generate_ngrams(text, 1))
    print("Bigrams:", generate_ngrams(text, 2))
    print("Trigrams:", generate_ngrams(text, 3))

    print("\nBigram frequencies:", ngram_frequency(text, 2))
        """
    },
    "demo": {
        "inputs": {"text": "the cat sat on the mat", "n": "2"},
        "run": "generate_ngrams(text, int(n))"
    }
}
