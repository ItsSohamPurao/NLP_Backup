CONCEPT = {
    "id": "tokenization",
    "title": "Tokenization",
    "summary": "Splitting text into tokens using regex and NLTK word tokenizer.",
    "tutorial": """
    <h2>Tokenization</h2>
    <p>Tokenization splits raw text into tokens (words, punctuation). This is the first step in most NLP pipelines.
    Challenges include handling contractions ("don't" → "do" + "n't"), hyphenated words, and special characters.</p>
    <p>Methods range from whitespace splitting to regex patterns to advanced tokenizers like NLTK's word_tokenize.</p>
    """,
    "code": {
        "python": '''
import re
import nltk
from nltk.tokenize import word_tokenize

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def regex_tokenize(text: str) -> list:
    """Simple regex-based tokenization"""
    return [t for t in re.split(r'\\W+', text) if t]

def nltk_tokenize(text: str) -> list:
    """NLTK word tokenization - handles contractions and punctuation"""
    return word_tokenize(text)

def whitespace_tokenize(text: str) -> list:
    """Basic whitespace splitting"""
    return text.split()

# Example usage
if __name__ == "__main__":
    text = "Hello, world! Don't forget NLP 101."

    print("Original text:", text)
    print("\\nRegex tokens:", regex_tokenize(text))
    print("NLTK tokens:", nltk_tokenize(text))
    print("Whitespace tokens:", whitespace_tokenize(text))

    # User input example
    user_text = input("Enter text to tokenize: ")
    print("\\nYour tokens:", nltk_tokenize(user_text))
'''
    },
    "demo": {
        "inputs": {"text": "Hello, world! Don't forget NLP 101."},
        "run": "nltk_tokenize(text)"
    }
}
