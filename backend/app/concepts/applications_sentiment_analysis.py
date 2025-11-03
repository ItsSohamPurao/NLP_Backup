CONCEPT = {
    "id": "applications_sentiment_analysis",
    "title": "Sentiment Analysis",
    "summary": "Determining emotional tone and polarity of text (positive, negative, neutral).",
    "tutorial": """
    <h2>Sentiment Analysis</h2>
    <p>Sentiment Analysis classifies text by emotional tone—positive, negative, or neutral. Applications include social media monitoring, product reviews, and customer feedback analysis.</p>
    <p>Approaches range from lexicon-based methods (using sentiment dictionaries) to supervised machine learning (training classifiers on labeled data) and deep learning (LSTM, BERT). Challenges include sarcasm, context-dependency, and domain adaptation.</p>
    """,
    "code": {
        "python": """
# Simple lexicon-based sentiment analysis
def sentiment_analysis(text: str) -> str:
    positive_words = {"good", "great", "excellent", "happy", "love", "wonderful"}
    negative_words = {"bad", "terrible", "awful", "hate", "poor", "sad"}

    words = text.lower().split()
    pos_count = sum(1 for w in words if w in positive_words)
    neg_count = sum(1 for w in words if w in negative_words)

    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"

if __name__ == "__main__":
    texts = [
        "This product is excellent and wonderful!",
        "This is terrible and awful.",
        "The weather is okay today."
    ]
    for text in texts:
        print(f"'{text}' -> {sentiment_analysis(text)}")
        """
    },
    "demo": {
        "inputs": {"text": "This product is excellent and wonderful!"},
        "run": "sentiment_analysis(text)"
    }
}
