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
        "python": """
# Simple keyword-based text categorization
def categorize_text(text: str) -> str:
    categories = {
        "sports": ["football", "basketball", "soccer", "game", "player"],
        "technology": ["computer", "software", "AI", "programming", "tech"],
        "politics": ["election", "government", "president", "vote", "policy"]
    }

    text_lower = text.lower()
    scores = {}

    for category, keywords in categories.items():
        score = sum(1 for kw in keywords if kw in text_lower)
        scores[category] = score

    return max(scores, key=scores.get) if max(scores.values()) > 0 else "Unknown"

if __name__ == "__main__":
    texts = [
        "The football game was exciting with great players",
        "New AI software revolutionizes programming",
        "Presidential election results announced"
    ]

    for text in texts:
        print(f"'{text[:40]}...' -> {categorize_text(text)}")
        """
    },
    "demo": {
        "inputs": {"text": "The football game was exciting with great players"},
        "run": "categorize_text(text)"
    }
}
