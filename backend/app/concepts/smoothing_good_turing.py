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
        "python": '''
import nltk
from nltk import word_tokenize
from collections import Counter

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

class GoodTuringSmoothingLM:
    """Good-Turing smoothing using frequency of frequencies"""
    def __init__(self, corpus: str):
        self.words = word_tokenize(corpus.lower())
        self.counts = Counter(self.words)

        # Frequency of frequencies: N_r = number of items with count r
        self.freq_of_freq = Counter(self.counts.values())
        self.N = len(self.words)
        self.V_seen = len(self.counts)

    def adjusted_count(self, word: str) -> float:
        """Calculate Good-Turing adjusted count"""
        word = word.lower()
        r = self.counts.get(word, 0)

        if r == 0:
            # Unseen words: use N_1 (number of words seen once)
            N_1 = self.freq_of_freq.get(1, 0)
            return N_1 / self.N if N_1 > 0 else 1e-10

        # c* = (r+1) * N_{r+1} / N_r
        N_r = self.freq_of_freq.get(r, 1)
        N_r_plus_1 = self.freq_of_freq.get(r + 1, 0)

        if N_r_plus_1 > 0:
            return (r + 1) * N_r_plus_1 / N_r
        return r  # fallback to original count

    def probability(self, word: str) -> float:
        """Calculate smoothed probability"""
        return self.adjusted_count(word) / self.N

    def get_details(self, word: str) -> dict:
        """Get detailed Good-Turing calculation"""
        word = word.lower()
        r = self.counts.get(word, 0)
        adj_count = self.adjusted_count(word)
        prob = self.probability(word)

        return {
            'word': word,
            'original_count': r,
            'adjusted_count': adj_count,
            'probability': prob,
            'N_r': self.freq_of_freq.get(r, 0),
            'N_r_plus_1': self.freq_of_freq.get(r + 1, 0)
        }

if __name__ == "__main__":
    # Example corpus
    corpus = "the cat sat on the mat the cat ate the rat on the rug"
    lm = GoodTuringSmoothingLM(corpus)

    print("Good-Turing Smoothing Demo")
    print(f"Corpus: {corpus}")
    print(f"Total tokens: {lm.N}, Unique words: {lm.V_seen}\\n")

    print("Frequency of Frequencies (N_r):")
    for r in sorted(lm.freq_of_freq.keys()):
        print(f"  N_{r} = {lm.freq_of_freq[r]} (words appearing {r} time(s))")

    print("\\nSmoothed Probabilities:")
    test_words = ["the", "cat", "sat", "rug", "dog", "elephant"]

    for word in test_words:
        details = lm.get_details(word)
        status = "seen" if details['original_count'] > 0 else "UNSEEN"
        print(f"  {word:10} ({status:6}): "
              f"count {details['original_count']:2} → {details['adjusted_count']:.4f}, "
              f"P = {details['probability']:.6f}")

    # Compare with Laplace
    print("\\n" + "="*60)
    print("Comparison with Laplace:")
    from collections import Counter as LaplaceCtr
    laplace_counts = LaplaceCtr(lm.words)
    V = len(set(lm.words))

    for word in ["the", "dog"]:
        gt_prob = lm.probability(word)
        laplace_prob = (laplace_counts.get(word.lower(), 0) + 1) / (lm.N + V)
        print(f"  {word:10}: Good-Turing = {gt_prob:.6f}, Laplace = {laplace_prob:.6f}")

    # User input
    print("\\n" + "="*60)
    user_corpus = input("Enter training corpus: ")
    user_word = input("Enter word to get probability: ")

    user_lm = GoodTuringSmoothingLM(user_corpus)
    result = user_lm.get_details(user_word)
    print(f"\\nGood-Turing smoothed probability of '{user_word}':")
    print(f"  Original count: {result['original_count']}")
    print(f"  Adjusted count: {result['adjusted_count']:.4f}")
    print(f"  Probability: {result['probability']:.6f}")
        '''
    },
    "demo": {
        "inputs": {"corpus": "the cat sat on the mat the cat", "word": "dog"},
        "run": "GoodTuringSmoothingLM(corpus).probability(word)"
    }
}
