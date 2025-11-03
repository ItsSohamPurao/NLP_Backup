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
        "python": '''
import nltk
from nltk import ngrams, word_tokenize
from nltk.probability import FreqDist
from collections import Counter

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def generate_ngrams(text: str, n: int = 2) -> list:
    """Generate n-grams from text using NLTK"""
    tokens = word_tokenize(text)
    n_grams = list(ngrams(tokens, n))
    return n_grams

def ngram_frequency(text: str, n: int = 2) -> dict:
    """Calculate n-gram frequencies"""
    n_grams = generate_ngrams(text, n)
    freq_dist = FreqDist(n_grams)
    return dict(freq_dist)

def get_most_common_ngrams(text: str, n: int = 2, top_k: int = 10) -> list:
    """Get the most common n-grams"""
    n_grams = generate_ngrams(text, n)
    freq_dist = FreqDist(n_grams)
    return freq_dist.most_common(top_k)

def generate_padded_ngrams(text: str, n: int = 2) -> list:
    """Generate n-grams with padding for sentence boundaries"""
    from nltk.util import pad_sequence
    tokens = word_tokenize(text)
    padded = pad_sequence(tokens, n,
                         pad_left=True, left_pad_symbol='<s>',
                         pad_right=True, right_pad_symbol='</s>')
    n_grams = list(ngrams(padded, n))
    return n_grams

if __name__ == "__main__":
    text = "The cat sat on the mat. The cat ate the rat."

    print("Original text:", text)
    print("\\nUnigrams:", generate_ngrams(text, 1)[:5])
    print("Bigrams:", generate_ngrams(text, 2)[:5])
    print("Trigrams:", generate_ngrams(text, 3)[:5])

    print("\\nBigram frequencies:")
    for ngram, freq in get_most_common_ngrams(text, 2, 5):
        print(f"  {ngram}: {freq}")

    print("\\nPadded trigrams (with sentence boundaries):")
    for trigram in generate_padded_ngrams(text, 3)[:5]:
        print(f"  {trigram}")

    # User input
    user_text = input("\\nEnter text to generate n-grams: ")
    user_n = int(input("Enter n (1 for unigrams, 2 for bigrams, etc.): "))

    result = generate_ngrams(user_text, user_n)
    print(f"\\n{user_n}-grams:")
    for ng in result:
        print(f"  {ng}")

    print(f"\\nMost common {user_n}-grams:")
    for ng, freq in get_most_common_ngrams(user_text, user_n, 5):
        print(f"  {ng}: {freq}")
        '''
    },
    "demo": {
        "inputs": {"text": "the cat sat on the mat", "n": "2"},
        "run": "generate_ngrams(text, int(n))"
    }
}
