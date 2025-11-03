CONCEPT = {
    "id": "semantic_ambiguity_wsds",
    "title": "Semantic Ambiguity and Word Sense Disambiguation",
    "summary": "Resolving which meaning of a polysemous word is used in context.",
    "tutorial": """
    <h2>Semantic Ambiguity and Word Sense Disambiguation</h2>
    <p>Semantic ambiguity arises when words have multiple senses. <strong>Word Sense Disambiguation (WSD)</strong> determines which sense is intended in context. Example: "bank" in "river bank" vs "financial bank".</p>
    <p>WSD approaches: (1) Knowledge-based (using dictionaries/WordNet), (2) Supervised (training classifiers on labeled data), (3) Unsupervised (clustering contexts). WSD improves machine translation, information retrieval, and text understanding.</p>
    """,
    "code": {
        "python": """
# Simple WSD using context keywords
class SimpleWSD:
    def __init__(self):
        # Sense indicators for "bank"
        self.sense_keywords = {
            "bank_financial": ["money", "account", "deposit", "loan", "ATM"],
            "bank_river": ["river", "water", "shore", "stream", "erosion"]
        }

    def disambiguate(self, word: str, context: str) -> str:
        if word.lower() != "bank":
            return "unknown_word"

        context_lower = context.lower()
        scores = {}

        for sense, keywords in self.sense_keywords.items():
            score = sum(1 for kw in keywords if kw in context_lower)
            scores[sense] = score

        # Return sense with highest score
        best_sense = max(scores, key=scores.get)
        return best_sense if scores[best_sense] > 0 else "unknown_sense"

if __name__ == "__main__":
    wsd = SimpleWSD()

    contexts = [
        "I deposited money at the bank",
        "We sat by the river bank",
        "The bank is closed today"
    ]

    for ctx in contexts:
        sense = wsd.disambiguate("bank", ctx)
        print(f"'{ctx}' -> {sense}")
        """
    },
    "demo": {
        "inputs": {"word": "bank", "context": "I deposited money at the bank"},
        "run": "SimpleWSD().disambiguate(word, context)"
    }
}
