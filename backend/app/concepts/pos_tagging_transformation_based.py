CONCEPT = {
    "id": "pos_tagging_transformation_based",
    "title": "Transformation-Based Learning (Brill Tagger)",
    "summary": "Learning ordered transformation rules from annotated data for POS tagging.",
    "tutorial": """
    <h2>Transformation-Based Learning (Brill Tagger)</h2>
    <p>Brill tagging uses transformation-based learning: start with baseline tags (e.g., most frequent tag per word), then learn ordered rules that correct errors. Rules like "Change NN to VB if previous word is 'to'" are learned from training data.</p>
    <p>This approach combines the interpretability of rule-based systems with the data-driven nature of statistical methods. Rules are human-readable and can be manually refined.</p>
    """,
    "code": {
        "python": """
# Simplified Brill-style transformation tagger
class BrillTagger:
    def __init__(self):
        # Baseline: most frequent tag per word
        self.baseline = {
            "the": "DT", "can": "MD", "fish": "NN",
            "run": "VB", "running": "VBG"
        }

        # Transformation rules: (condition, old_tag, new_tag)
        self.rules = [
            (lambda w, prev: prev == "DT", "VB", "NN"),  # After DT, VB→NN
            (lambda w, prev: w.endswith("ing"), "NN", "VBG"),  # -ing → VBG
            (lambda w, prev: prev == "to", "NN", "VB")  # After 'to', NN→VB
        ]

    def tag(self, sentence: str) -> list:
        words = sentence.lower().split()
        tags = [self.baseline.get(w, "NN") for w in words]

        # Apply transformation rules
        for i, word in enumerate(words):
            prev_word = words[i-1] if i > 0 else None
            for condition, old_tag, new_tag in self.rules:
                if tags[i] == old_tag and condition(word, prev_word):
                    tags[i] = new_tag
                    break

        return list(zip(words, tags))

if __name__ == "__main__":
    tagger = BrillTagger()
    sentences = ["the fish can run", "the running can"]

    for sent in sentences:
        print(f"{sent} → {tagger.tag(sent)}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the fish can run"},
        "run": "BrillTagger().tag(sentence)"
    }
}
