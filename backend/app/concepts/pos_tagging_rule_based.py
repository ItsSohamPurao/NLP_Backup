CONCEPT = {
    "id": "pos_tagging_rule_based",
    "title": "Rule-Based POS Tagging",
    "summary": "Using hand-crafted rules and lexicons for part-of-speech tagging.",
    "tutorial": """
    <h2>Rule-Based POS Tagging</h2>
    <p>Rule-based taggers use manually created rules and dictionaries. Rules can be contextual: "if word ends in '-ing' and follows a determiner, tag as VBG (gerund)". A lexicon provides default tags for known words.</p>
    <p>Advantages: interpretable, no training data needed. Disadvantages: labor-intensive rule creation, difficulty handling exceptions, and limited coverage of unknown words.</p>
    """,
    "code": {
        "python": """
# Enhanced rule-based POS tagger
class RuleBasedPOSTagger:
    def __init__(self):
        self.lexicon = {
            "the": "DT", "a": "DT", "an": "DT",
            "cat": "NN", "dog": "NN",
            "run": "VB", "running": "VBG"
        }

    def apply_rules(self, word: str, prev_tag: str = None) -> str:
        # Rule 1: Words ending in -ing are likely VBG
        if word.endswith("ing"):
            return "VBG"

        # Rule 2: Words ending in -ed are likely VBD (past tense)
        if word.endswith("ed"):
            return "VBD"

        # Rule 3: Words ending in -ly are likely RB (adverb)
        if word.endswith("ly"):
            return "RB"

        # Rule 4: After determiner, likely noun or adjective
        if prev_tag == "DT":
            return "NN"

        # Default: lookup in lexicon
        return self.lexicon.get(word, "NN")

    def tag(self, sentence: str) -> list:
        words = sentence.lower().split()
        tagged = []
        prev_tag = None

        for word in words:
            tag = self.apply_rules(word, prev_tag)
            tagged.append((word, tag))
            prev_tag = tag

        return tagged

if __name__ == "__main__":
    tagger = RuleBasedPOSTagger()
    sentences = [
        "the cat running quickly",
        "the dog walked slowly"
    ]

    for sent in sentences:
        print(f"{sent} → {tagger.tag(sent)}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the cat running quickly"},
        "run": "RuleBasedPOSTagger().tag(sentence)"
    }
}
