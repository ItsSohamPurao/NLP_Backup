CONCEPT = {
    "id": "corpus_analysis_frequency",
    "title": "Corpus Analysis: Frequency Distribution",
    "summary": "Analyzing word and n-gram frequencies in text corpora.",
    "tutorial": """
    <h2>Corpus Analysis: Frequency Distribution</h2>
    <p>Frequency distribution reveals how often words appear in a corpus. This follows Zipf's Law: a small number of words appear very frequently, while most words are rare. Frequency analysis supports vocabulary selection, keyword extraction, and statistical language modeling.</p>
    <p>Techniques include word frequency counts, cumulative frequency plots, and hapax legomena (words appearing once) identification.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, FreqDist
from nltk.corpus import brown
from collections import Counter
import math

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

def frequency_distribution(text: str, top_n: int = 10) -> dict:
    """Analyze frequency distribution using NLTK FreqDist"""
    words = word_tokenize(text.lower())
    words = [w for w in words if w.isalpha()]

    freq = FreqDist(words)
    total = len(words)

    # Calculate statistics
    hapax = [word for word in freq if freq[word] == 1]

    return {
        "total_tokens": total,
        "unique_tokens": len(freq),
        "most_common": dict(freq.most_common(top_n)),
        "hapax_count": len(hapax),
        "hapax_examples": hapax[:5],
        "type_token_ratio": round(len(freq) / total, 4) if total > 0 else 0
    }

def analyze_zipf_law(corpus_name: str = "brown"):
    """Demonstrate Zipf's law using Brown corpus"""
    words = [w.lower() for w in brown.words() if w.isalpha()]
    freq_dist = FreqDist(words)

    # Top words follow Zipf's law: rank * frequency ~ constant
    top_10 = freq_dist.most_common(10)

    zipf_analysis = []
    for rank, (word, freq) in enumerate(top_10, 1):
        zipf_product = rank * freq
        zipf_analysis.append({
            "rank": rank,
            "word": word,
            "frequency": freq,
            "rank_x_freq": zipf_product
        })

    return {
        "corpus": corpus_name,
        "total_words": len(words),
        "unique_words": len(freq_dist),
        "zipf_distribution": zipf_analysis
    }

if __name__ == "__main__":
    corpus = "the cat sat on the mat and the dog sat on the log the cat likes the mat"

    print("Frequency Distribution Analysis\\n")
    print("="*60)
    result = frequency_distribution(corpus, 5)

    print("Frequency Analysis:")
    for key, value in result.items():
        print(f"  {key}: {value}")

    # Zipf's Law demonstration
    print("\\n" + "="*60)
    print("\\nZipf's Law Analysis (Brown Corpus):")
    zipf_result = analyze_zipf_law()
    print(f"Total words: {zipf_result['total_words']:,}")
    print(f"Unique words: {zipf_result['unique_words']:,}")
    print("\\nTop 10 words (demonstrating Zipf's law):")
    for item in zipf_result['zipf_distribution']:
        print(f"  Rank {item['rank']}: '{item['word']}' - freq={item['frequency']:,}, rank*freq={item['rank_x_freq']:,}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text for frequency analysis: ")
    user_result = frequency_distribution(user_text, 10)
    print("\\nYour text analysis:")
    for key, value in user_result.items():
        print(f"  {key}: {value}")
        '''
    },
    "demo": {
        "inputs": {"text": "the cat sat on the mat and the dog sat on the log the cat likes the mat"},
        "run": "frequency_distribution(text, 10)"
    }
}
