CONCEPT = {
    "id": "computational_tools_text_analysis",
    "title": "Computational Tools for Text Analysis",
    "summary": "Overview of NLP libraries and tools: NLTK, spaCy, Stanford CoreNLP.",
    "tutorial": """
    <h2>Computational Tools for Text Analysis</h2>
    <p>Modern NLP relies on powerful libraries: <strong>NLTK</strong> (Natural Language Toolkit) provides comprehensive resources for teaching and research; <strong>spaCy</strong> offers production-ready, fast processing; <strong>Stanford CoreNLP</strong> provides robust linguistic analysis; <strong>Transformers (Hugging Face)</strong> enables state-of-the-art models.</p>
    <p>These tools provide tokenization, POS tagging, parsing, NER, and more, abstracting complex algorithms into simple APIs.</p>
    """,
    "code": {
        "python": """
# Example using basic Python text processing
# (NLTK/spaCy would be imported in real scenarios)
import re

class SimpleTextAnalyzer:
    @staticmethod
    def tokenize(text: str) -> list:
        return re.findall(r'\w+', text.lower())

    @staticmethod
    def word_count(text: str) -> int:
        return len(SimpleTextAnalyzer.tokenize(text))

    @staticmethod
    def unique_words(text: str) -> int:
        return len(set(SimpleTextAnalyzer.tokenize(text)))

if __name__ == "__main__":
    text = "NLP tools make text analysis simple and fast"
    analyzer = SimpleTextAnalyzer()
    print(f"Text: {text}")
    print(f"Tokens: {analyzer.tokenize(text)}")
    print(f"Word count: {analyzer.word_count(text)}")
    print(f"Unique words: {analyzer.unique_words(text)}")
        """
    },
    "demo": {
        "inputs": {"text": "NLP tools make text analysis simple and fast"},
        "run": "SimpleTextAnalyzer().tokenize(text)"
    }
}
