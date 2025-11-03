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
        "python": '''
import nltk
from nltk import CFG, RecursiveDescentParser, ShiftReduceParser

# Define a simple CFG
grammar = CFG.fromstring("""
    S -> NP VP
    NP -> DT NN | PRP
    VP -> VB | VB NP
    DT -> 'the' | 'a'
    NN -> 'cat' | 'dog'
    VB -> 'sat' | 'chased'
    PRP -> 'I'
""")

def top_down_parse(sentence: str):
    """Parse using top-down recursive descent parser"""
    parser = RecursiveDescentParser(grammar)
    tokens = sentence.lower().split()
    trees = list(parser.parse(tokens))
    return trees

def bottom_up_parse(sentence: str):
    """Parse using bottom-up shift-reduce parser"""
    parser = ShiftReduceParser(grammar)
    tokens = sentence.lower().split()
    trees = list(parser.parse(tokens))
    return trees

if __name__ == "__main__":
    sentences = [
        "the cat sat",
        "I chased the dog",
        "the dog chased a cat"
    ]

    for sent in sentences:
        print("="*60)
        print(f"Sentence: {sent}\\n")

        # Top-down
        print("Top-Down (Recursive Descent):")
        td_trees = top_down_parse(sent)
        if td_trees:
            print(f"  Found {len(td_trees)} parse(s)")
            td_trees[0].pretty_print()
        else:
            print("  No parse found")

        # Bottom-up
        print("\\nBottom-Up (Shift-Reduce):")
        bu_trees = bottom_up_parse(sent)
        if bu_trees:
            print(f"  Found {len(bu_trees)} parse(s)")
            bu_trees[0].pretty_print()
        else:
            print("  No parse found")
        print()

    # User input
    user_sent = input("Enter a sentence to parse: ")
    print("\\nTop-down result:")
    td = top_down_parse(user_sent)
    if td:
        td[0].pretty_print()
    else:
        print("No parse")

    print("\\nBottom-up result:")
    bu = bottom_up_parse(user_sent)
    if bu:
        bu[0].pretty_print()
    else:
        print("No parse")
        '''
    },
    "demo": {
        "inputs": {"sentence": "the cat sat"},
        "run": "top_down_parse(sentence)"
    }
}
