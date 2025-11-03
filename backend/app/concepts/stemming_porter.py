CONCEPT = {
    "id": "stemming_porter",
    "title": "Porter Stemmer",
    "summary": "Reducing words to their stem using the Porter stemming algorithm with NLTK.",
    "tutorial": """
    <h2>Porter Stemmer</h2>
    <p>Stemming reduces words to their root form by removing affixes. The Porter Stemmer (1980) uses a series of rules to strip suffixes.
    For example: "running" → "run", "flies" → "fli".</p>
    <p>While fast and simple, stemming can be aggressive and produce non-words. It's useful for information retrieval where exact word forms matter less than semantic similarity.</p>
    """,
    "code": {
        "python": '''
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
import nltk

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def porter_stem_word(word: str) -> str:
    """Stem a single word using Porter Stemmer"""
    stemmer = PorterStemmer()
    return stemmer.stem(word)

def porter_stem_text(text: str) -> list:
    """Stem all words in a text"""
    stemmer = PorterStemmer()
    words = word_tokenize(text)
    return [(word, stemmer.stem(word)) for word in words if word.isalpha()]

# Example usage
if __name__ == "__main__":
    # Test words
    words = ["running", "flies", "easily", "happiness", "coded", "programming"]

    stemmer = PorterStemmer()

    print("Porter Stemmer Examples:")
    for word in words:
        stemmed = stemmer.stem(word)
        print(f"  {word:15} → {stemmed}")

    # Stem a sentence
    sentence = "The programmers are running tests and easily coding solutions"
    print(f"\\nOriginal: {sentence}")
    print("Stemmed pairs:")
    for original, stemmed in porter_stem_text(sentence):
        print(f"  {original:15} → {stemmed}")

    # User input
    user_word = input("\\nEnter a word to stem: ")
    print(f"Stem of '{user_word}': {porter_stem_word(user_word)}")
'''
    },
    "demo": {
        "inputs": {"word": "running"},
        "run": "porter_stem_word(word)"
    }
}
