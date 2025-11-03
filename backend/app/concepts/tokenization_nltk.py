CONCEPT = {
    "id": "tokenization_nltk",
    "title": "Tokenization in NLTK",
    "summary": "Using NLTK's tokenizers for word and sentence segmentation.",
    "tutorial": """
    <h2>Tokenization in NLTK</h2>
    <p>NLTK provides various tokenizers: <code>word_tokenize()</code> for words, <code>sent_tokenize()</code> for sentences, and specialized tokenizers like <code>TweetTokenizer</code> for social media. These handle edge cases better than simple regex splitting.</p>
    <p>NLTK tokenizers use trained models (Punkt for sentences) and handle contractions, punctuation, and abbreviations intelligently.</p>
    """,
    "code": {
        "python": """
# Simulating NLTK-style tokenization without dependency
import re

def word_tokenize_simple(text: str) -> list:
    # Enhanced regex for better tokenization
    pattern = r"\w+(?:'\w+)?|[^\w\s]"
    return re.findall(pattern, text)

def sent_tokenize_simple(text: str) -> list:
    # Simple sentence splitting on . ! ?
    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]

if __name__ == "__main__":
    text = "Dr. Smith doesn't live in N.Y. anymore! Why did he leave?"

    print("Words:", word_tokenize_simple(text))
    print("Sentences:", sent_tokenize_simple(text))
        """
    },
    "demo": {
        "inputs": {"text": "Dr. Smith doesn't live in N.Y. anymore!"},
        "run": "word_tokenize_simple(text)"
    }
}
