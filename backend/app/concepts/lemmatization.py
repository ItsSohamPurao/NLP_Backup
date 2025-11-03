CONCEPT = {
    "id": "lemmatization",
    "title": "Lemmatization",
    "summary": "Converting words to their dictionary form (lemma) using NLTK WordNetLemmatizer.",
    "tutorial": """
    <h2>Lemmatization</h2>
    <p>Lemmatization reduces words to their base dictionary form (lemma) while ensuring the result is a valid word. Unlike stemming, it uses vocabulary and morphological analysis: "running" → "run", "better" → "good", "was" → "be".</p>
    <p>Lemmatization requires POS tags for accuracy (e.g., "meeting" as noun vs verb). It's more accurate than stemming but slower. NLTK's WordNetLemmatizer provides this functionality.</p>
    """,
    "code": {
        "python": '''
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from nltk.corpus import wordnet
import nltk

# Ensure NLTK data is available
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)

def lemmatize_word(word: str, pos='v') -> str:
    """Lemmatize a single word with POS tag"""
    lemmatizer = WordNetLemmatizer()
    return lemmatizer.lemmatize(word.lower(), pos=pos)

def lemmatize_text(text: str) -> list:
    """Lemmatize all words in text"""
    lemmatizer = WordNetLemmatizer()
    words = word_tokenize(text)
    return [(word, lemmatizer.lemmatize(word.lower())) for word in words if word.isalpha()]

def lemmatize_with_pos(text: str) -> list:
    """Advanced lemmatization using POS tags"""
    lemmatizer = WordNetLemmatizer()
    words = word_tokenize(text)
    pos_tags = nltk.pos_tag(words)

    results = []
    for word, tag in pos_tags:
        if not word.isalpha():
            continue
        # Convert Penn Treebank tag to WordNet tag
        wn_tag = get_wordnet_pos(tag)
        lemma = lemmatizer.lemmatize(word.lower(), pos=wn_tag)
        results.append((word, lemma, tag))
    return results

def get_wordnet_pos(treebank_tag):
    """Convert Penn Treebank POS tag to WordNet POS tag"""
    if treebank_tag.startswith('J'):
        return wordnet.ADJ
    elif treebank_tag.startswith('V'):
        return wordnet.VERB
    elif treebank_tag.startswith('N'):
        return wordnet.NOUN
    elif treebank_tag.startswith('R'):
        return wordnet.ADV
    else:
        return wordnet.NOUN

# Example usage
if __name__ == "__main__":
    words = ["running", "ran", "better", "flies", "geese", "is", "was", "meeting"]

    lemmatizer = WordNetLemmatizer()

    print("Lemmatization Examples (as verbs):")
    for word in words:
        lemma = lemmatizer.lemmatize(word, pos='v')
        print(f"  {word:12} → {lemma}")

    # Lemmatize a sentence
    sentence = "The geese were running and meeting near the better location"
    print(f"\\nOriginal: {sentence}")
    print("\\nLemmatized (with POS):")
    for word, lemma, pos in lemmatize_with_pos(sentence):
        print(f"  {word:12} ({pos:4}) → {lemma}")

    # User input
    user_word = input("\\nEnter a word to lemmatize: ")
    user_pos = input("POS (n/v/a/r, default=v): ").strip() or 'v'
    print(f"Lemma: {lemmatize_word(user_word, user_pos)}")
'''
    },
    "demo": {
        "inputs": {"word": "running", "pos": "v"},
        "run": "lemmatize_word(word, pos)"
    }
}
