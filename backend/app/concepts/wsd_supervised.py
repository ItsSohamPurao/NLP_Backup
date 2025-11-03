CONCEPT = {
    "id": "wsd_supervised",
    "title": "Supervised WSD",
    "summary": "Machine learning approaches to WSD using labeled training data.",
    "tutorial": """
    <h2>Supervised Word Sense Disambiguation</h2>
    <p>Supervised WSD trains classifiers on sense-annotated corpora. Features include context words (bag-of-words, n-grams), collocations, POS tags, and word embeddings. Classifiers range from Naive Bayes, SVM to neural networks (LSTM, BERT).</p>
    <p>Supervised methods achieve high accuracy but require expensive labeled data for each ambiguous word. Semi-supervised and active learning help reduce annotation cost. Modern approaches use contextualized embeddings (ELMo, BERT) which capture sense variation.</p>
    """,
    "code": {
        "python": """
# Simplified supervised WSD using feature-based classification
class SupervisedWSD:
    def __init__(self):
        # Pre-trained model (simplified as rules for demo)
        # In practice: trained classifier (SVM, neural net)
        self.model = {
            "bank": {
                "features": {
                    "money": "bank_financial",
                    "deposit": "bank_financial",
                    "loan": "bank_financial",
                    "river": "bank_river",
                    "water": "bank_river",
                    "shore": "bank_river"
                }
            }
        }

    def extract_features(self, context: str) -> set:
        # Simple bag-of-words features
        return set(context.lower().split())

    def classify(self, word: str, context: str) -> str:
        if word.lower() not in self.model:
            return "unknown_word"

        features = self.extract_features(context)
        feature_map = self.model[word.lower()]["features"]

        # Vote: count features for each sense
        votes = {}
        for feature in features:
            if feature in feature_map:
                sense = feature_map[feature]
                votes[sense] = votes.get(sense, 0) + 1

        if not votes:
            return "unknown_sense"

        return max(votes, key=votes.get)

if __name__ == "__main__":
    classifier = SupervisedWSD()

    test_contexts = [
        ("bank", "I need to deposit money at the bank"),
        ("bank", "The river bank was muddy and wet"),
        ("bank", "She works at a bank downtown")
    ]

    for word, context in test_contexts:
        sense = classifier.classify(word, context)
        print(f"'{context[:40]}...' -> {sense}")
        """
    },
    "demo": {
        "inputs": {"word": "bank", "context": "I need to deposit money at the bank"},
        "run": "SupervisedWSD().classify(word, context)"
    }
}
