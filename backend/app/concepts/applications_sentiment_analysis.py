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
        "python": '''
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Ensure NLTK data is available
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon', quiet=True)

def analyze_sentiment(text: str) -> dict:
    """Perform sentiment analysis using VADER"""
    sia = SentimentIntensityAnalyzer()
    scores = sia.polarity_scores(text)
    return scores

def get_sentiment_label(scores: dict) -> str:
    """Convert VADER scores to simple label"""
    compound = scores['compound']
    if compound >= 0.05:
        return "Positive"
    elif compound <= -0.05:
        return "Negative"
    else:
        return "Neutral"

def analyze_with_explanation(text: str) -> dict:
    """Analyze sentiment and provide detailed explanation"""
    scores = analyze_sentiment(text)
    label = get_sentiment_label(scores)

    return {
        'text': text,
        'label': label,
        'scores': scores,
        'explanation': f"Compound: {scores['compound']:.3f} "
                      f"(Positive: {scores['pos']:.3f}, "
                      f"Neutral: {scores['neu']:.3f}, "
                      f"Negative: {scores['neg']:.3f})"
    }

if __name__ == "__main__":
    texts = [
        "This product is excellent and wonderful!",
        "This is terrible and awful.",
        "The weather is okay today.",
        "I absolutely love this! It's amazing and fantastic!",
        "Worst experience ever. Completely disappointed.",
        "It's not bad, but not great either."
    ]

    print("VADER Sentiment Analysis\\n")
    for text in texts:
        result = analyze_with_explanation(text)
        print(f"Text: {result['text']}")
        print(f"  Label: {result['label']}")
        print(f"  {result['explanation']}")
        print()

    # User input
    user_text = input("Enter text to analyze sentiment: ")
    result = analyze_with_explanation(user_text)
    print(f"\\nSentiment: {result['label']}")
    print(f"Details: {result['explanation']}")
        '''
    },
    "demo": {
        "inputs": {"text": "This product is excellent and wonderful!"},
        "run": "analyze_with_explanation(text)"
    }
}
