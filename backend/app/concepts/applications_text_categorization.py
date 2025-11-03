CONCEPT = {
    "id": "applications_text_categorization",
    "title": "Text Categorization",
    "summary": "Classifying documents into predefined categories or topics.",
    "tutorial": """
    <h2>Text Categorization</h2>
    <p>Text Categorization (also called text classification) assigns documents to predefined categories. Examples include spam detection, topic labeling, and genre classification.</p>
    <p>Common approaches use feature extraction (TF-IDF, word embeddings) combined with classifiers (Naive Bayes, SVM, neural networks). Multi-label classification allows documents to belong to multiple categories simultaneously.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize
from nltk.classify import NaiveBayesClassifier
from nltk.corpus import stopwords
from collections import Counter

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('stopwords', quiet=True)

# Training data
training_data = [
    ("The football game was exciting with great players", "sports"),
    ("Basketball tournament finals happening this weekend", "sports"),
    ("Soccer team wins championship match", "sports"),
    ("Tennis player breaks world record", "sports"),
    ("New AI software revolutionizes programming", "technology"),
    ("Machine learning algorithms improve daily", "technology"),
    ("Cloud computing services expand globally", "technology"),
    ("Latest smartphone features advanced camera", "technology"),
    ("Presidential election results announced", "politics"),
    ("Government passes new healthcare policy", "politics"),
    ("Senate votes on infrastructure bill", "politics"),
    ("Mayor announces city development plan", "politics")
]

def extract_features(text: str) -> dict:
    """Extract features from text for classification"""
    words = word_tokenize(text.lower())
    try:
        stop_words = set(stopwords.words('english'))
    except:
        stop_words = set(['the', 'a', 'an', 'in', 'of', 'to', 'for', 'is', 'was'])

    # Filter stopwords and keep only alpha tokens
    words = [w for w in words if w.isalpha() and w not in stop_words]

    # Create feature dict
    return {word: True for word in words}

def categorize_text(text: str) -> str:
    """Simple keyword-based text categorization"""
    categories = {
        "sports": ["football", "basketball", "soccer", "game", "player", "team", "match", "tournament"],
        "technology": ["computer", "software", "AI", "programming", "tech", "machine", "learning", "cloud"],
        "politics": ["election", "government", "president", "vote", "policy", "senate", "mayor"]
    }

    text_lower = text.lower()
    scores = {}

    for category, keywords in categories.items():
        score = sum(1 for kw in keywords if kw in text_lower)
        scores[category] = score

    return max(scores, key=scores.get) if max(scores.values()) > 0 else "Unknown"

def train_classifier() -> NaiveBayesClassifier:
    """Train Naive Bayes classifier on training data"""
    # Extract features for training
    feature_sets = [(extract_features(text), label) for text, label in training_data]

    # Train classifier
    classifier = NaiveBayesClassifier.train(feature_sets)
    return classifier

def classify_text_nltk(text: str) -> dict:
    """Classify text using NLTK Naive Bayes classifier"""
    classifier = train_classifier()
    features = extract_features(text)
    category = classifier.classify(features)

    # Get probability distribution
    prob_dist = classifier.prob_classify(features)
    confidence = prob_dist.prob(category)

    # Get all probabilities
    all_probs = {label: prob_dist.prob(label) for label in prob_dist.samples()}

    return {
        "text": text,
        "category": category,
        "confidence": round(confidence, 4),
        "all_probabilities": {k: round(v, 4) for k, v in sorted(all_probs.items(), key=lambda x: x[1], reverse=True)}
    }

if __name__ == "__main__":
    print("Text Categorization Demo\\n")
    print("="*60)

    # Test texts
    test_texts = [
        "The football game was exciting with great players",
        "New AI software revolutionizes programming",
        "Presidential election results announced",
        "Basketball championship finals this weekend",
        "Cloud computing technology advances rapidly"
    ]

    # Keyword-based categorization
    print("1. Keyword-based Categorization:\\n")
    for text in test_texts:
        category = categorize_text(text)
        print(f"Text: {text}")
        print(f"Category: {category}\\n")

    # NLTK Naive Bayes categorization
    print("\\n2. NLTK Naive Bayes Categorization:\\n")
    for text in test_texts:
        result = classify_text_nltk(text)
        print(f"Text: {result['text']}")
        print(f"Category: {result['category']} (confidence: {result['confidence']})")
        print(f"All probabilities: {result['all_probabilities']}\\n")

    # User input
    print("="*60)
    user_text = input("\\nEnter text to categorize: ")
    user_result = classify_text_nltk(user_text)
    print(f"\\nCategory: {user_result['category']}")
    print(f"Confidence: {user_result['confidence']}")
    print(f"Probabilities: {user_result['all_probabilities']}")
        '''
    },
    "demo": {
        "inputs": {"text": "The football game was exciting with great players"},
        "run": "classify_text_nltk(text)"
    }
}
