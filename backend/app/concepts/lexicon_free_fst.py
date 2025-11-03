CONCEPT = {
    "id": "lexicon_free_fst",
    "title": "Lexicon-Free FST",
    "summary": "Finite State Transducers for morphological analysis without fixed dictionaries.",
    "tutorial": """
    <h2>Lexicon-Free Finite State Transducers</h2>
    <p>Finite State Transducers (FST) map input sequences to output sequences through state transitions. Lexicon-free FSTs handle morphology using rules rather than exhaustive word lists, making them efficient for agglutinative languages with complex word formation.</p>
    <p>FSTs can model phonological rules, morphological processes (prefixing, suffixing), and orthographic changes. They're compact and fast but require careful rule design.</p>
    """,
    "code": {
        "python": """
# Simple FST for plural formation
class SimpleFST:
    def __init__(self):
        # Rules for plural formation
        self.rules = [
            (r'y$', 'ies'),  # baby -> babies
            (r's$', 'ses'),  # bus -> buses
            (r'x$', 'xes'),  # box -> boxes
            (r'ch$', 'ches'),  # church -> churches
            (r'$', 's')  # default: add 's'
        ]

    def pluralize(self, word: str) -> str:
        import re
        for pattern, replacement in self.rules:
            if re.search(pattern, word):
                return re.sub(pattern, replacement, word)
        return word + 's'

if __name__ == "__main__":
    fst = SimpleFST()
    words = ["cat", "baby", "bus", "box", "church"]

    print("Plural formation using FST:")
    for word in words:
        print(f"  {word} → {fst.pluralize(word)}")
        """
    },
    "demo": {
        "inputs": {"word": "baby"},
        "run": "SimpleFST().pluralize(word)"
    }
}
