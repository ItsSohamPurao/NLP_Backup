CONCEPT = {
    "id": "pos_tagging_overview",
    "title": "POS Tagging Overview",
    "summary": "Assigning part-of-speech tags to words in context.",
    "tutorial": """
    <h2>Part-of-Speech (POS) Tagging</h2>
    <p>POS tagging assigns grammatical categories (noun, verb, adjective, etc.) to each word in a sentence. This is crucial for parsing, information extraction, and semantic analysis. Tags like NN (noun), VB (verb), JJ (adjective) follow tagsets like Penn Treebank.</p>
    <p>Challenges include handling ambiguity ("book" can be noun or verb) and unknown words. Approaches range from rule-based to statistical (HMM, CRF) to neural models (BiLSTM).</p>
    """,
    "code": {
        "python": """
# Simple rule-based POS tagger
class SimplePOSTagger:
    def __init__(self):
        # Simplified lexicon
        self.lexicon = {
            "the": "DT", "a": "DT",
            "cat": "NN", "dog": "NN", "book": "NN",
            "runs": "VB", "sat": "VB", "reads": "VB",
            "quick": "JJ", "brown": "JJ"
        }

    def tag(self, sentence: str) -> list:
        words = sentence.lower().split()
        tagged = []

        for word in words:
            tag = self.lexicon.get(word, "NN")  # default to noun
            tagged.append((word, tag))

        return tagged

if __name__ == "__main__":
    tagger = SimplePOSTagger()
    sentence = "the quick brown cat runs"

    tagged = tagger.tag(sentence)
    print(f"Sentence: {sentence}")
    print(f"Tagged: {tagged}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the quick brown cat runs"},
        "run": "SimplePOSTagger().tag(sentence)"
    }
}
