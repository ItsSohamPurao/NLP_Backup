CONCEPT = {
    "id": "smoothing_good_turing",
    "title": "Good-Turing Smoothing",
    "summary": "Statistical smoothing based on frequency-of-frequencies for better probability estimation.",
    "tutorial": """
    <h2>Good-Turing Smoothing</h2>
    <p>Good-Turing smoothing uses the frequency of frequencies to re-estimate probabilities. The key insight: use the count of items seen once (N₁) to estimate the total probability of unseen items. For an item with count r, adjusted count c* = (r+1) × N_{r+1} / N_r.</p>
    <p>This method redistributes probability mass from frequent events to rare/unseen events more accurately than Laplace. It's based on statistical principles and works well in practice, especially for small to medium corpora.</p>
    """,
    "code": {
        "python": """
from collections import Counter

class GoodTuringSmoothingLM:
    def __init__(self, corpus: str):
        self.words = corpus.split()
        self.counts = Counter(self.words)

        # Frequency of frequencies: N_r = number of items with count r
        self.freq_of_freq = Counter(self.counts.values())
        self.N = len(self.words)

    def adjusted_count(self, word: str) -> float:
        r = self.counts.get(word, 0)

        if r == 0:
            # Unseen words: use N_1 / N
            N_1 = self.freq_of_freq.get(1, 0)
            return N_1 / self.N if N_1 > 0 else 1e-10

        # c* = (r+1) * N_{r+1} / N_r
        N_r = self.freq_of_freq.get(r, 1)
        N_r_plus_1 = self.freq_of_freq.get(r + 1, 0)

        if N_r_plus_1 > 0:
            return (r + 1) * N_r_plus_1 / N_r
        return r  # fallback to original count

    def probability(self, word: str) -> float:
        return self.adjusted_count(word) / self.N

if __name__ == "__main__":
    corpus = "the cat sat on the mat the cat"
    lm = GoodTuringSmoothingLM(corpus)

    test_words = ["the", "cat", "sat", "dog"]  # "dog" is unseen

    print("Good-Turing Smoothing:")
    print(f"Frequency of frequencies: {dict(lm.freq_of_freq)}")
    print("\nProbabilities:")
    for word in test_words:
        prob = lm.probability(word)
        print(f"  P({word}) = {prob:.4f}")
        """
    },
    "demo": {
        "inputs": {"corpus": "the cat sat on the mat the cat", "word": "dog"},
        "run": "GoodTuringSmoothingLM(corpus).probability(word)"
    }
}
