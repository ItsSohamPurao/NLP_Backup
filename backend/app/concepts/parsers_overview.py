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
        "python": '''
import nltk
from nltk import CFG, ChartParser, word_tokenize

# Define a simple context-free grammar
grammar = CFG.fromstring("""
    S -> NP VP
    NP -> DT NN | DT JJ NN | PRP
    VP -> VB | VB NP | VB NP PP
    PP -> IN NP
    DT -> 'the' | 'a'
    NN -> 'cat' | 'dog' | 'park'
    JJ -> 'big' | 'small'
    VB -> 'chased' | 'saw' | 'ran'
    IN -> 'in' | 'on'
    PRP -> 'I' | 'he'
""")

def parse_sentence(sentence: str):
    """Parse sentence using CFG"""
    parser = ChartParser(grammar)
    tokens = sentence.lower().split()
    trees = list(parser.parse(tokens))
    return trees

def display_parse_trees(sentence: str):
    """Parse and display all parse trees"""
    trees = parse_sentence(sentence)
    if trees:
        print(f"Found {len(trees)} parse tree(s) for: {sentence}")
        for i, tree in enumerate(trees, 1):
            print(f"\\nParse {i}:")
            tree.pretty_print()
    else:
        print(f"No parse found for: {sentence}")
    return trees

if __name__ == "__main__":
    sentences = [
        "the cat chased the dog",
        "the big dog saw a cat",
        "I ran in the park"
    ]

    for sent in sentences:
        print("="*60)
        trees = display_parse_trees(sent)

    # User input
    print("\\n" + "="*60)
    user_sent = input("Enter a sentence to parse: ")
    display_parse_trees(user_sent)
        '''
    },
    "demo": {
        "inputs": {"sentence": "the cat chased the dog"},
        "run": "parse_sentence(sentence)"
    }
}
