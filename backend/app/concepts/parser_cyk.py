CONCEPT = {
    "id": "parser_cyk",
    "title": "CYK Parser",
    "summary": "Cocke-Younger-Kasami algorithm for parsing with Chomsky Normal Form grammars.",
    "tutorial": """
    <h2>CYK (Cocke-Younger-Kasami) Parser</h2>
    <p>CYK is a bottom-up dynamic programming algorithm for parsing. It requires grammars in Chomsky Normal Form (CNF): rules are either A → BC (two non-terminals) or A → a (single terminal). CYK fills a chart: cell[i][j] contains non-terminals that can derive substring from position i with length j.</p>
    <p>Time complexity: O(n³|G|) where n is sentence length. CYK guarantees finding a parse if one exists and handles ambiguity by storing all possible parses.</p>
    """,
    "code": {
        "python": """
# CYK parser implementation
class CYKParser:
    def __init__(self):
        # CNF Grammar: A -> BC or A -> a
        # S -> NP VP, NP -> DT NN, VP -> VB NP
        self.binary_rules = {
            ("NP", "VP"): "S",
            ("DT", "NN"): "NP",
            ("VB", "NP"): "VP"
        }
        self.unary_rules = {
            "the": "DT", "a": "DT",
            "cat": "NN", "dog": "NN",
            "saw": "VB", "chased": "VB"
        }

    def parse(self, words: list) -> bool:
        n = len(words)
        # Chart: chart[i][j] = set of non-terminals for span [i, i+j)
        chart = [[set() for _ in range(n + 1)] for _ in range(n)]

        # Fill diagonal: unary rules
        for i, word in enumerate(words):
            if word in self.unary_rules:
                chart[i][1].add(self.unary_rules[word])

        # Fill chart bottom-up
        for length in range(2, n + 1):  # span length
            for i in range(n - length + 1):  # start position
                for k in range(1, length):  # split point
                    left = chart[i][k]
                    right = chart[i + k][length - k]

                    for l_sym in left:
                        for r_sym in right:
                            if (l_sym, r_sym) in self.binary_rules:
                                parent = self.binary_rules[(l_sym, r_sym)]
                                chart[i][length].add(parent)

        # Check if S spans entire sentence
        return "S" in chart[0][n]

if __name__ == "__main__":
    parser = CYKParser()
    sentences = [
        ["the", "cat", "saw", "a", "dog"],
        ["cat", "the", "saw"]  # invalid
    ]

    for sent in sentences:
        result = parser.parse(sent)
        print(f"{' '.join(sent)}: {'Valid' if result else 'Invalid'}")
        """
    },
    "demo": {
        "inputs": {"sentence": "the cat saw a dog"},
        "run": "CYKParser().parse(sentence.split())"
    }
}
