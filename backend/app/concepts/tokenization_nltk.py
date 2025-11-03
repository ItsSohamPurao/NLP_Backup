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
        "python": '''
import nltk
from nltk import word_tokenize, sent_tokenize
from nltk.tokenize import TweetTokenizer, WordPunctTokenizer

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def demo_word_tokenize(text: str) -> list:
    """Standard word tokenization"""
    return word_tokenize(text)

def demo_sent_tokenize(text: str) -> list:
    """Sentence tokenization using Punkt"""
    return sent_tokenize(text)

def demo_tweet_tokenize(text: str) -> list:
    """Twitter-aware tokenization (preserves hashtags, @mentions)"""
    tokenizer = TweetTokenizer()
    return tokenizer.tokenize(text)

def compare_tokenizers(text: str) -> dict:
    """Compare different NLTK tokenizers"""
    return {
        'word_tokenize': word_tokenize(text),
        'sent_tokenize': sent_tokenize(text),
        'tweet_tokenize': TweetTokenizer().tokenize(text),
        'wordpunct_tokenize': WordPunctTokenizer().tokenize(text)
    }

if __name__ == "__main__":
    # Example 1: Handling abbreviations and contractions
    text1 = "Dr. Smith doesn't live in N.Y. anymore! Why did he leave?"

    print("NLTK Tokenization Examples\\n")
    print("="*60)
    print(f"Text: {text1}\\n")
    print(f"Words: {word_tokenize(text1)}")
    print(f"Sentences: {sent_tokenize(text1)}")

    # Example 2: Social media text
    text2 = "Hey @john! Check out #NLP 🚀 It's awesome :)"
    print("\\n" + "="*60)
    print(f"Tweet: {text2}\\n")
    print(f"Standard: {word_tokenize(text2)}")
    print(f"Tweet tokenizer: {TweetTokenizer().tokenize(text2)}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text to tokenize: ")
    user_results = compare_tokenizers(user_text)

    print("\\nTokenization Results:")
    for tokenizer_name, tokens in user_results.items():
        print(f"\\n{tokenizer_name}:")
        print(f"  {tokens}")
        '''
    },
    "demo": {
        "inputs": {"text": "Dr. Smith doesn't live in N.Y. Check out #NLP @john!"},
        "run": "compare_tokenizers(text)"
    }
}
