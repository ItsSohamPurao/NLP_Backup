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
        "python": '''
import nltk
from nltk import RegexpTagger, word_tokenize
from nltk.tag import UnigramTagger

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def create_rule_based_tagger():
    """Create a rule-based POS tagger using regex patterns"""
    # Define patterns: (regex, tag)
    patterns = [
        (r'.*ing$', 'VBG'),              # gerunds
        (r'.*ed$', 'VBD'),               # past tense verbs
        (r'.*es$', 'VBZ'),               # 3rd person singular present
        (r'.*ould$', 'MD'),              # modals
        (r'.*\\'s$', 'NN$'),             # possessive nouns
        (r'.*s$', 'NNS'),                # plural nouns
        (r'^-?[0-9]+(.[0-9]+)?$', 'CD'), # cardinal numbers
        (r'.*ly$', 'RB'),                # adverbs
        (r'.*able$', 'JJ'),              # adjectives
        (r'.*ness$', 'NN'),              # nouns
        (r'.*ment$', 'NN'),              # nouns
        (r'^[A-Z].*$', 'NNP'),           # proper nouns
        (r'.*', 'NN')                    # default noun
    ]
    return RegexpTagger(patterns)

def tag_with_rules(text: str) -> list:
    """Tag text using rule-based approach"""
    tagger = create_rule_based_tagger()
    tokens = word_tokenize(text)
    return tagger.tag(tokens)

if __name__ == "__main__":
    tagger = create_rule_based_tagger()

    sentences = [
        "The cat is running quickly",
        "Dogs walked slowly yesterday",
        "She carefully opened the wooden boxes"
    ]

    for sent in sentences:
        tokens = word_tokenize(sent)
        tagged = tagger.tag(tokens)
        print(f"\\nSentence: {sent}")
        print(f"Tagged: {tagged}")

    # User input
    user_text = input("\\nEnter a sentence to tag with rules: ")
    result = tag_with_rules(user_text)
    print("\\nRule-based POS tags:")
    for word, tag in result:
        print(f"  {word:15} → {tag}")
        '''
    },
    "demo": {
        "inputs": {"text": "the cat running quickly"},
        "run": "tag_with_rules(text)"
    }
}
