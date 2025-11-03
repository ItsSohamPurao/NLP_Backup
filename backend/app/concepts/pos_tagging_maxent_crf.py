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
        "python": """
# Simplified feature-based tagger (MaxEnt-style)
class MaxEntStyleTagger:
    def __init__(self):
        # Feature weights (learned from data in real MaxEnt)
        self.weights = {
            "word=the": {"DT": 1.5, "NN": 0.1},
            "word=run": {"VB": 1.2, "NN": 0.3},
            "suffix=ing": {"VBG": 1.8, "NN": 0.2},
            "suffix=ed": {"VBD": 1.5, "JJ": 0.5},
            "prev=DT": {"NN": 1.0, "JJ": 0.8}
        }

    def extract_features(self, word: str, prev_tag: str = None) -> list:
        features = [f"word={word}"]
        if len(word) >= 3:
            features.append(f"suffix={word[-3:]}")
        if prev_tag:
            features.append(f"prev={prev_tag}")
        return features

    def score_tag(self, word: str, tag: str, prev_tag: str = None) -> float:
        features = self.extract_features(word, prev_tag)
        score = 0.0
        for feat in features:
            if feat in self.weights and tag in self.weights[feat]:
                score += self.weights[feat][tag]
        return score

    def tag(self, sentence: str) -> list:
        words = sentence.lower().split()
        tagged = []
        prev_tag = None

        for word in words:
            # Find tag with highest score
            candidates = ["DT", "NN", "VB", "VBG", "VBD", "JJ"]
            best_tag = max(candidates, key=lambda t: self.score_tag(word, t, prev_tag))
            tagged.append((word, best_tag))
            prev_tag = best_tag

        return tagged

if __name__ == "__main__":
    tagger = MaxEntStyleTagger()
    sentences = ["the cat running", "dogs walked"]

    for sent in sentences:
        print(f"{sent} → {tagger.tag(sent)}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the cat running"},
        "run": "MaxEntStyleTagger().tag(sentence)"
    }
}
