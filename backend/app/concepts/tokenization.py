CONCEPT = {
    "id": "tokenization",
    "title": "Tokenization",
    "summary": "Splitting text into tokens using simple rules and libraries.",
    "tutorial": """
    <h2>Tokenization</h2>
    <p>Tokenization splits raw text into tokens (words, punctuation). This is the first step in most NLP pipelines. Challenges include handling contractions ("don't" → "do" + "n't"), hyphenated words, and special characters.</p>
    <p>Methods range from whitespace splitting to regex patterns to subword tokenization (BPE, WordPiece) used in modern transformers.</p>
    """,
    "code": {
        "python": """
import re

def regex_tokenize(text: str) -> list:
    # Split on non-word characters, keep words and numbers
    return [t for t in re.split(r'\W+', text) if t]

def whitespace_tokenize(text: str) -> list:
    # Simple whitespace splitting
    return text.split()

if __name__ == "__main__":
    s = "Hello, world! NLP 101."
    print("Regex tokenization:", regex_tokenize(s))
    print("Whitespace tokenization:", whitespace_tokenize(s))
        """
    },
    "demo": {
        "inputs": {"text": "Hello, world! NLP 101."},
        "run": "regex_tokenize(text)"
    }
}
