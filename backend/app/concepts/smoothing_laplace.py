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
        "python": '''
import nltk
from nltk import word_tokenize
from nltk.lm import Laplace
from nltk.lm.preprocessing import padded_everygram_pipeline
from collections import Counter

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

class LaplaceSmoothingLM:
    """Simple Laplace (Add-1) smoothing implementation"""
    def __init__(self, corpus: str):
        self.words = word_tokenize(corpus.lower())
        self.vocab = set(self.words)
        self.counts = Counter(self.words)
        self.N = len(self.words)
        self.V = len(self.vocab)

    def probability(self, word: str) -> float:
        """Calculate smoothed probability: P(word) = (count(word) + 1) / (N + V)"""
        word = word.lower()
        count = self.counts.get(word, 0)
        return (count + 1) / (self.N + self.V)

    def probability_with_details(self, word: str) -> dict:
        """Return detailed probability calculation"""
        word = word.lower()
        count = self.counts.get(word, 0)
        prob = (count + 1) / (self.N + self.V)
        return {
            'word': word,
            'original_count': count,
            'smoothed_count': count + 1,
            'vocabulary_size': self.V,
            'corpus_size': self.N,
            'probability': prob
        }

def train_nltk_laplace_model(text: str, n: int = 2):
    """Train NLTK Laplace smoothed n-gram model"""
    tokens = word_tokenize(text.lower())
    train_data, vocab = padded_everygram_pipeline(n, [tokens])
    lm = Laplace(n)
    lm.fit(train_data, vocab)
    return lm

if __name__ == "__main__":
    # Example corpus
    corpus = "the cat sat on the mat the cat ate the rat"
    lm = LaplaceSmoothingLM(corpus)

    print("Laplace (Add-1) Smoothing Demo")
    print(f"Corpus: {corpus}")
    print(f"Vocabulary size: {lm.V}, Corpus size: {lm.N}\\n")

    test_words = ["the", "cat", "sat", "dog", "elephant"]

    print("Smoothed Probabilities:")
    for word in test_words:
        details = lm.probability_with_details(word)
        status = "seen" if details['original_count'] > 0 else "UNSEEN"
        print(f"  {word:10} ({status:6}): P = {details['probability']:.6f} "
              f"[count: {details['original_count']} → {details['smoothed_count']}]")

    # NLTK Laplace bigram model
    print("\\n" + "="*60)
    print("NLTK Laplace Bigram Model:")
    nltk_lm = train_nltk_laplace_model(corpus, n=2)
    test_bigrams = [("the", "cat"), ("cat", "sat"), ("dog", "barks")]
    for w1, w2 in test_bigrams:
        prob = nltk_lm.score(w2, [w1])
        print(f"  P({w2} | {w1}) = {prob:.6f}")

    # User input
    print("\\n" + "="*60)
    user_corpus = input("Enter training corpus: ")
    user_word = input("Enter word to get probability: ")

    user_lm = LaplaceSmoothingLM(user_corpus)
    result = user_lm.probability_with_details(user_word)
    print(f"\\nSmoothed probability of '{user_word}':")
    print(f"  Original count: {result['original_count']}")
    print(f"  Smoothed count: {result['smoothed_count']}")
    print(f"  Probability: {result['probability']:.6f}")
        '''
    },
    "demo": {
        "inputs": {"corpus": "the cat sat on the mat", "word": "dog"},
        "run": "LaplaceSmoothingLM(corpus).probability(word)"
    }
}
