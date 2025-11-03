CONCEPT = {
    "id": "pos_tagging_transformation_based",
    "title": "Transformation-Based Learning (Brill Tagger)",
    "summary": "Learning ordered transformation rules from annotated data for POS tagging.",
    "tutorial": """
    <h2>Transformation-Based Learning (Brill Tagger)</h2>
    <p>Brill tagging uses transformation-based learning: start with baseline tags (e.g., most frequent tag per word), then learn ordered rules that correct errors. Rules like "Change NN to VB if previous word is 'to'" are learned from training data.</p>
    <p>This approach combines the interpretability of rule-based systems with the data-driven nature of statistical methods. Rules are human-readable and can be manually refined.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.tag import UnigramTagger, BrillTaggerTrainer
from nltk.tag.brill import Template, nltkdemo18
from nltk.corpus import treebank
from nltk import word_tokenize

# Ensure NLTK data is available
try:
    nltk.data.find('corpora/treebank')
except LookupError:
    nltk.download('treebank', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def train_brill_tagger():
    """Train a Brill tagger on Treebank corpus"""
    # Get training data
    train_sents = treebank.tagged_sents()[:2000]
    test_sents = treebank.tagged_sents()[2000:2500]

    # Create baseline tagger (Unigram)
    baseline = UnigramTagger(train_sents)

    # Define templates for transformation rules
    templates = nltkdemo18()

    # Train Brill tagger
    trainer = BrillTaggerTrainer(baseline, templates, trace=0)
    brill_tagger = trainer.train(train_sents, max_rules=100)

    return brill_tagger, baseline

def tag_with_brill(text: str) -> list:
    """Tag text using Brill transformation-based tagger"""
    brill_tagger, _ = train_brill_tagger()
    tokens = word_tokenize(text)
    return brill_tagger.tag(tokens)

def show_brill_rules(num_rules=10):
    """Display learned transformation rules"""
    brill_tagger, baseline = train_brill_tagger()
    print(f"Learned {len(brill_tagger.rules())} transformation rules")
    print(f"\\nFirst {num_rules} rules:")
    for i, rule in enumerate(brill_tagger.rules()[:num_rules], 1):
        print(f"{i}. {rule}")

if __name__ == "__main__":
    print("Training Brill Tagger (this may take a moment)...")
    brill_tagger, baseline = train_brill_tagger()

    # Show some learned rules
    print(f"\\nLearned {len(brill_tagger.rules())} transformation rules")
    print("\\nFirst 5 rules:")
    for i, rule in enumerate(brill_tagger.rules()[:5], 1):
        print(f"  {i}. {rule}")

    # Tag example sentences
    sentences = [
        "The fish can swim",
        "I will run to the store",
        "She is running fast"
    ]

    print("\\nTagging examples:")
    for sent in sentences:
        tokens = word_tokenize(sent)
        tagged = brill_tagger.tag(tokens)
        print(f"\\n{sent}")
        print(f"  {tagged}")

    # User input
    user_text = input("\\nEnter a sentence to tag with Brill tagger: ")
    result = tag_with_brill(user_text)
    print("\\nBrill POS tags:")
    for word, tag in result:
        print(f"  {word:15} → {tag}")
        '''
    },
    "demo": {
        "inputs": {"text": "the fish can run"},
        "run": "tag_with_brill(text)"
    }
}
