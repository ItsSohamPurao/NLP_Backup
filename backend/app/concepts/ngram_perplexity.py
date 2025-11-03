CONCEPT = {
    "id": "ngram_perplexity",
    "title": "N-gram Language Models and Perplexity",
    "summary": "Probabilistic language models and their evaluation using perplexity.",
    "tutorial": """
    <h2>N-gram Language Models and Perplexity</h2>
    <p>N-gram language models assign probabilities to word sequences using conditional probabilities: P(w_n | w_{n-1}, ..., w_{n-k+1}). Perplexity measures model quality—lower perplexity indicates better prediction.</p>
    <p>Perplexity is the inverse probability of the test set, normalized by the number of words. A perplexity of 100 means the model is as confused as if it had to choose among 100 words at each step.</p>
    """,
    "code": {
        "python": """
from collections import Counter, defaultdict
import math

def train_bigram_model(text: str) -> dict:
    words = text.split()
    bigram_counts = Counter(zip(words[:-1], words[1:]))
    unigram_counts = Counter(words)

    # P(w2|w1) = count(w1,w2) / count(w1)
    model = {}
    for (w1, w2), count in bigram_counts.items():
        model[(w1, w2)] = count / unigram_counts[w1]

    return model

def calculate_perplexity(test_text: str, model: dict) -> float:
    words = test_text.split()
    log_prob = 0
    N = len(words) - 1

    for i in range(N):
        prob = model.get((words[i], words[i+1]), 1e-10)  # smoothing
        log_prob += math.log(prob)

    perplexity = math.exp(-log_prob / N)
    return perplexity

if __name__ == "__main__":
    train = "the cat sat on the mat"
    test = "the cat sat"

    model = train_bigram_model(train)
    perp = calculate_perplexity(test, model)

    print(f"Bigram model: {dict(list(model.items())[:3])}")
    print(f"Perplexity: {perp:.2f}")
        """
    },
    "demo": {
        "inputs": {"train": "the cat sat on the mat", "test": "the cat sat"},
        "run": "calculate_perplexity(test, train_bigram_model(train))"
    }
}
