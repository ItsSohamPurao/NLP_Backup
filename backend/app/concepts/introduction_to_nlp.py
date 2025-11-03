CONCEPT = {
    "id": "introduction_to_nlp",
    "title": "Introduction to NLP",
    "summary": "Overview of Natural Language Processing and its core challenges.",
    "tutorial": """
    <h2>Introduction to Natural Language Processing</h2>
    <p>Natural Language Processing (NLP) is a subfield of artificial intelligence concerned with enabling computers to understand, interpret, and generate human language. NLP combines computational linguistics, machine learning, and deep learning to process text and speech data.</p>
    <p>Core challenges include handling ambiguity, understanding context, managing variability in language structure, and capturing semantic meaning. Applications range from machine translation to sentiment analysis.</p>
    """,
    "code": {
        "python": """
# Simple NLP example: word frequency analysis
from collections import Counter

def word_frequency(text: str) -> dict:
    words = text.lower().split()
    return dict(Counter(words).most_common(5))

if __name__ == "__main__":
    sample = "NLP is exciting. NLP helps machines understand language."
    print(word_frequency(sample))
    # Output: {'nlp': 2, 'is': 1, 'exciting.': 1, 'helps': 1, 'machines': 1}
        """
    },
    "demo": {
        "inputs": {"text": "NLP is exciting. NLP helps machines understand language."},
        "run": "word_frequency(text)"
    }
}
