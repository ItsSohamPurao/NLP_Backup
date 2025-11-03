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
        "python": '''
import nltk
from nltk import word_tokenize, FreqDist
from collections import Counter

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def word_frequency(text: str) -> dict:
    """Analyze word frequency using NLTK tokenization"""
    tokens = word_tokenize(text.lower())
    words = [w for w in tokens if w.isalpha()]  # Remove punctuation
    freq_dist = FreqDist(words)
    return dict(freq_dist.most_common(10))

def analyze_text(text: str) -> dict:
    """Comprehensive NLP analysis of text"""
    tokens = word_tokenize(text)
    words = [w for w in tokens if w.isalpha()]

    return {
        'total_tokens': len(tokens),
        'total_words': len(words),
        'unique_words': len(set(words)),
        'avg_word_length': sum(len(w) for w in words) / len(words) if words else 0,
        'top_5_words': dict(FreqDist([w.lower() for w in words]).most_common(5))
    }

if __name__ == "__main__":
    sample = "NLP is exciting. NLP helps machines understand language."

    print("Word Frequency Analysis with NLTK")
    print(f"Text: {sample}\\n")

    freq = word_frequency(sample)
    print("Top 10 words:")
    for word, count in freq.items():
        print(f"  {word}: {count}")

    print("\\nDetailed Analysis:")
    analysis = analyze_text(sample)
    for key, value in analysis.items():
        print(f"  {key}: {value}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text to analyze: ")
    user_analysis = analyze_text(user_text)
    print("\\nAnalysis Results:")
    for key, value in user_analysis.items():
        print(f"  {key}: {value}")
        '''
    },
    "demo": {
        "inputs": {"text": "NLP is exciting. NLP helps machines understand natural language processing."},
        "run": "analyze_text(text)"
    }
}
