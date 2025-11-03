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
        "python": '''
import nltk
from nltk import word_tokenize, ngrams
from nltk.lm import MLE, Laplace
from nltk.lm.preprocessing import padded_everygram_pipeline
from collections import Counter
import math

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def train_bigram_model(text: str):
    """Train a bigram language model with Laplace smoothing"""
    tokens = word_tokenize(text.lower())

    # Prepare training data with padding
    n = 2  # bigram
    train_data, vocab = padded_everygram_pipeline(n, [tokens])

    # Train model with Laplace smoothing
    lm = Laplace(n)
    lm.fit(train_data, vocab)

    return lm

def calculate_perplexity(model, test_text: str) -> float:
    """Calculate perplexity of test text given a language model"""
    tokens = word_tokenize(test_text.lower())
    test_data = [ngrams(tokens, model.order, pad_left=True, pad_right=True,
                       left_pad_symbol='<s>', right_pad_symbol='</s>')]

    return model.perplexity(tokens)

def simple_perplexity_demo(train_text: str, test_text: str) -> float:
    """Simple bigram perplexity calculation"""
    train_words = train_text.lower().split()
    test_words = test_text.lower().split()

    # Count bigrams and unigrams
    bigram_counts = Counter(zip(train_words[:-1], train_words[1:]))
    unigram_counts = Counter(train_words)

    # Calculate probabilities with add-1 smoothing
    V = len(set(train_words))
    log_prob = 0
    N = len(test_words) - 1

    for i in range(N):
        bigram = (test_words[i], test_words[i+1])
        bigram_count = bigram_counts.get(bigram, 0)
        unigram_count = unigram_counts.get(test_words[i], 0)

        # Laplace smoothing
        prob = (bigram_count + 1) / (unigram_count + V)
        log_prob += math.log(prob)

    perplexity = math.exp(-log_prob / N)
    return perplexity

if __name__ == "__main__":
    # Simple demo
    train = "the cat sat on the mat the cat ate the rat"
    test = "the cat sat"

    print("Simple Perplexity Demo:")
    simple_perp = simple_perplexity_demo(train, test)
    print(f"Training text: {train}")
    print(f"Test text: {test}")
    print(f"Perplexity: {simple_perp:.2f}")

    # NLTK language model
    print("\\nNLTK Language Model with Laplace Smoothing:")
    lm = train_bigram_model(train)
    perp = calculate_perplexity(lm, test)
    print(f"Perplexity: {perp:.2f}")

    # Show some probabilities
    print("\\nSample bigram probabilities:")
    test_bigrams = [("the", "cat"), ("cat", "sat"), ("sat", "on")]
    for w1, w2 in test_bigrams:
        prob = lm.score(w2, [w1])
        print(f"  P({w2} | {w1}) = {prob:.4f}")

    # User input
    print("\\n" + "="*50)
    user_train = input("Enter training text: ")
    user_test = input("Enter test text: ")

    lm = train_bigram_model(user_train)
    perp = calculate_perplexity(lm, user_test)
    print(f"\\nPerplexity: {perp:.2f}")
    print("Lower perplexity means better prediction!")
        '''
    },
    "demo": {
        "inputs": {"train": "the cat sat on the mat", "test": "the cat sat"},
        "run": "calculate_perplexity(test, train_bigram_model(train))"
    }
}
