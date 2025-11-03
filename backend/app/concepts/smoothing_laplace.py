CONCEPT = {
    "id": "smoothing_laplace",
    "title": "Laplace (Add-One) Smoothing",
    "summary": "Adding constant to all counts to handle unseen n-grams in language models.",
    "tutorial": """
    <h2>Laplace (Add-One) Smoothing</h2>
    <p>Laplace smoothing addresses the zero-probability problem in n-gram models by adding 1 to all counts. This ensures unseen events have non-zero probability. For unigram: P(w) = (count(w) + 1) / (N + V), where N is total tokens and V is vocabulary size.</p>
    <p>While simple, Laplace smoothing tends to over-allocate probability mass to unseen events, making it less effective for large vocabularies. More sophisticated methods like Good-Turing or Kneser-Ney are preferred in practice.</p>
    """,
    "code": {
        "python": """
from collections import Counter

class LaplaceSmoothingLM:
    def __init__(self, corpus: str):
        self.words = corpus.split()
        self.vocab = set(self.words)
        self.counts = Counter(self.words)
        self.N = len(self.words)
        self.V = len(self.vocab)

    def probability(self, word: str) -> float:
        # P(word) = (count(word) + 1) / (N + V)
        count = self.counts.get(word, 0)
        return (count + 1) / (self.N + self.V)

if __name__ == "__main__":
    corpus = "the cat sat on the mat"
    lm = LaplaceSmoothingLM(corpus)

    test_words = ["the", "cat", "dog"]  # "dog" is unseen

    print("Laplace Smoothing Probabilities:")
    for word in test_words:
        prob = lm.probability(word)
        print(f"  P({word}) = {prob:.4f}")
        """
    },
    "demo": {
        "inputs": {"corpus": "the cat sat on the mat", "word": "dog"},
        "run": "LaplaceSmoothingLM(corpus).probability(word)"
    }
}
