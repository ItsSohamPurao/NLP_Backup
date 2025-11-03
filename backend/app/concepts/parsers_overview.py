CONCEPT = {
    "id": "parsers_overview",
    "title": "Parsers Overview",
    "summary": "Syntactic parsing: analyzing grammatical structure of sentences.",
    "tutorial": """
    <h2>Parsers Overview</h2>
    <p>Syntactic parsing analyzes sentence structure using grammar rules. Two main types: <strong>constituency parsing</strong> (phrase structure trees with NP, VP, etc.) and <strong>dependency parsing</strong> (word-to-word relations like subject, object).</p>
    <p>Parsing approaches include rule-based (CFG parsers), statistical (probabilistic CFG), and neural (transition-based, graph-based). Parsers are essential for machine translation, information extraction, and semantic analysis.</p>
    """,
    "code": {
        "python": """
# Simple constituency representation
class ParseTree:
    def __init__(self, label: str, children=None):
        self.label = label
        self.children = children or []

    def __repr__(self, level=0):
        ret = "  " * level + f"({self.label}"
        if not self.children:
            return ret + ")"
        ret += "\n"
        for child in self.children:
            if isinstance(child, ParseTree):
                ret += child.__repr__(level + 1) + "\n"
            else:
                ret += "  " * (level + 1) + str(child) + "\n"
        ret += "  " * level + ")"
        return ret

if __name__ == "__main__":
    # (S (NP the cat) (VP sat))
    tree = ParseTree("S", [
        ParseTree("NP", ["the", "cat"]),
        ParseTree("VP", ["sat"])
    ])

    print("Parse Tree:")
    print(tree)
        """
    },
    "demo": {
        "inputs": {"sentence": "the cat sat"},
        "run": "ParseTree representation"
    }
}
