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
        "python": """
from collections import Counter
import math

def frequency_distribution(text: str, top_n: int = 5) -> dict:
    words = text.lower().split()
    freq = Counter(words)
    total = len(words)

    # Calculate statistics
    hapax = [word for word, count in freq.items() if count == 1]

    return {
        "total_tokens": total,
        "unique_tokens": len(freq),
        "most_common": freq.most_common(top_n),
        "hapax_count": len(hapax),
        "hapax_examples": hapax[:3]
    }

if __name__ == "__main__":
    corpus = "the cat sat on the mat and the dog sat on the log"
    result = frequency_distribution(corpus, 3)

    print("Frequency Analysis:")
    for key, value in result.items():
        print(f"  {key}: {value}")
        """
    },
    "demo": {
        "inputs": {"text": "the cat sat on the mat and the dog sat on the log"},
        "run": "frequency_distribution(text, 3)"
    }
}
