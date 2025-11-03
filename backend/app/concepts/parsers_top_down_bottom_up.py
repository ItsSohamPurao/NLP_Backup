CONCEPT = {
    "id": "parsers_top_down_bottom_up",
    "title": "Top-Down and Bottom-Up Parsing",
    "summary": "Two fundamental parsing strategies for context-free grammars.",
    "tutorial": """
    <h2>Top-Down and Bottom-Up Parsing</h2>
    <p><strong>Top-down parsing</strong> starts from the root (S) and expands non-terminals until matching the input. Recursive descent is a simple top-down method. Challenge: may explore many wrong paths (backtracking).</p>
    <p><strong>Bottom-up parsing</strong> starts from words and builds up to the root. Shift-reduce parsing is common. Challenge: deciding when to shift (read word) vs reduce (apply rule). Both can be optimized with dynamic programming (chart parsing).</p>
    """,
    "code": {
        "python": """
# Simple recursive descent parser (top-down)
class SimpleTopDownParser:
    def __init__(self):
        # Grammar: S -> NP VP, NP -> DT NN, VP -> VB
        self.grammar = {
            "S": [["NP", "VP"]],
            "NP": [["DT", "NN"]],
            "VP": [["VB"]]
        }
        self.lexicon = {
            "DT": ["the", "a"],
            "NN": ["cat", "dog"],
            "VB": ["sat", "ran"]
        }

    def parse(self, words: list, symbol: str = "S", pos: int = 0):
        # Base case: terminal
        if symbol in self.lexicon:
            if pos < len(words) and words[pos] in self.lexicon[symbol]:
                return pos + 1, symbol
            return None, None

        # Recursive case: non-terminal
        if symbol not in self.grammar:
            return None, None

        for production in self.grammar[symbol]:
            current_pos = pos
            children = []
            success = True

            for child_symbol in production:
                new_pos, child = self.parse(words, child_symbol, current_pos)
                if new_pos is None:
                    success = False
                    break
                children.append(child)
                current_pos = new_pos

            if success and current_pos <= len(words):
                return current_pos, (symbol, children)

        return None, None

if __name__ == "__main__":
    parser = SimpleTopDownParser()
    sentence = ["the", "cat", "sat"]

    pos, tree = parser.parse(sentence)
    print(f"Sentence: {sentence}")
    print(f"Parse: {tree if tree else 'Failed'}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the cat sat"},
        "run": "SimpleTopDownParser().parse(sentence.split())"
    }
}
