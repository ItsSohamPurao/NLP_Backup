CONCEPT = {
    "id": "pos_tagging_maxent_crf",
    "title": "MaxEnt and CRF for POS Tagging",
    "summary": "Maximum Entropy and Conditional Random Fields for sequence tagging.",
    "tutorial": """
    <h2>MaxEnt and CRF for POS Tagging</h2>
    <p><strong>Maximum Entropy (MaxEnt)</strong> models classify each word independently using features (word identity, suffixes, capitalization, context). <strong>Conditional Random Fields (CRF)</strong> extend this to sequence labeling, modeling dependencies between adjacent tags.</p>
    <p>CRFs define P(tags|words) directly, avoiding the label bias problem of HMMs. Features can be rich (n-grams, orthographic patterns). CRFs were state-of-the-art before neural models and still perform competitively.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.corpus import treebank
from nltk import word_tokenize
from collections import defaultdict

# Ensure NLTK data is available
try:
    nltk.data.find('corpora/treebank')
except LookupError:
    nltk.download('treebank', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def extract_features(sentence, i):
    """Extract features for word at position i"""
    word = sentence[i]
    features = {
        'word': word.lower(),
        'is_capitalized': word[0].isupper(),
        'is_all_caps': word.isupper(),
        'is_all_lower': word.islower(),
        'prefix-1': word[0] if len(word) >= 1 else '',
        'prefix-2': word[:2] if len(word) >= 2 else '',
        'prefix-3': word[:3] if len(word) >= 3 else '',
        'suffix-1': word[-1] if len(word) >= 1 else '',
        'suffix-2': word[-2:] if len(word) >= 2 else '',
        'suffix-3': word[-3:] if len(word) >= 3 else '',
        'prev_word': sentence[i-1].lower() if i > 0 else '<START>',
        'next_word': sentence[i+1].lower() if i < len(sentence)-1 else '<END>',
        'is_numeric': word.isdigit(),
        'has_hyphen': '-' in word
    }
    return features

def train_maxent_style_tagger():
    """Train a feature-based tagger using classifier"""
    # Get training data
    train_sents = treebank.tagged_sents()[:2000]

    # Prepare training data with features
    featuresets = []
    for sent in train_sents:
        words = [w for w, t in sent]
        for i, (word, tag) in enumerate(sent):
            features = extract_features(words, i)
            featuresets.append((features, tag))

    # Train classifier (using Naive Bayes as MaxEnt can be slow)
    print("Training classifier...")
    classifier = nltk.NaiveBayesClassifier.train(featuresets[:10000])

    return classifier

def tag_with_maxent_style(text: str) -> list:
    """Tag text using feature-based classifier"""
    classifier = train_maxent_style_tagger()
    tokens = word_tokenize(text)

    tagged = []
    for i, word in enumerate(tokens):
        features = extract_features(tokens, i)
        tag = classifier.classify(features)
        tagged.append((word, tag))

    return tagged

if __name__ == "__main__":
    print("MaxEnt/CRF-Style POS Tagging")
    print("Note: Real CRF requires sklearn-crfsuite package\\n")

    # Train and show informative features
    classifier = train_maxent_style_tagger()
    print("\\nMost informative features:")
    classifier.show_most_informative_features(10)

    # Tag example sentences
    sentences = [
        "The cat is running quickly",
        "Dogs walked slowly yesterday"
    ]

    print("\\nTagging examples:")
    for sent in sentences:
        result = tag_with_maxent_style(sent)
        print(f"\\n{sent}")
        print(f"  {result}")

    # User input
    user_text = input("\\nEnter a sentence to tag: ")
    result = tag_with_maxent_style(user_text)
    print("\\nMaxEnt-style POS tags:")
    for word, tag in result:
        print(f"  {word:15} → {tag}")
        '''
    },
    "demo": {
        "inputs": {"text": "the cat running"},
        "run": "tag_with_maxent_style(text)"
    }
}
