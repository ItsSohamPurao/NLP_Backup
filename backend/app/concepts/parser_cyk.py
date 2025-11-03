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
        "python": '''
import nltk
from nltk.parse import ChartParser
from nltk import CFG, Nonterminal

# CYK requires Chomsky Normal Form (CNF)
# All rules are either A -> BC (binary) or A -> a (unary/terminal)
cnf_grammar = CFG.fromstring("""
    S -> NP VP
    NP -> DT NN
    VP -> VB NP
    DT -> 'the' | 'a'
    NN -> 'cat' | 'dog' | 'mouse'
    VB -> 'saw' | 'chased' | 'ate'
""")

def cyk_parse(sentence: str):
    """Parse using CYK algorithm with chart parser"""
    parser = ChartParser(cnf_grammar)
    tokens = sentence.lower().split()
    trees = list(parser.parse(tokens))
    return trees

def cyk_recognize(sentence: str) -> bool:
    """Check if sentence is grammatical using CYK"""
    trees = cyk_parse(sentence)
    return len(trees) > 0

def cyk_demo(sentence: str):
    """Demonstrate CYK parsing"""
    print(f"Input: {sentence}")
    trees = cyk_parse(sentence)

    if trees:
        print(f"✓ Valid (found {len(trees)} parse(s))")
        print("\\nParse tree:")
        trees[0].pretty_print()

        # Show chart parsing steps
        print("\\nChart structure (simplified):")
        print(f"  Tokens: {sentence.split()}")
        print(f"  Result: Sentence spans from 0 to {len(sentence.split())}")
    else:
        print("✗ Invalid (no parse found)")

    return trees

if __name__ == "__main__":
    sentences = [
        "the cat saw a dog",
        "a dog chased the mouse",
        "the mouse ate a cat",
        "cat the saw dog"  # invalid word order
    ]

    print("CYK Parser Demo (Chomsky Normal Form)\\n")
    for sent in sentences:
        print("="*60)
        cyk_demo(sent)
        print()

    # User input
    print("="*60)
    user_sent = input("Enter a sentence to parse with CYK: ")
    cyk_demo(user_sent)
        '''
    },
    "demo": {
        "inputs": {"sentence": "the cat saw a dog"},
        "run": "cyk_parse(sentence)"
    }
}
