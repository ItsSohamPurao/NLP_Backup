CONCEPT = {
    "id": "wsd_lesk",
    "title": "Lesk Algorithm for WSD",
    "summary": "Dictionary-based WSD using definition overlap with context.",
    "tutorial": """
    <h2>Lesk Algorithm for Word Sense Disambiguation</h2>
    <p>The Lesk algorithm (1986) is a knowledge-based WSD method that compares dictionary definitions of word senses with the context. The sense whose definition has the most overlap (shared words) with the context is selected.</p>
    <p>Example: For "bank" in "I went to the bank to deposit money", compare definitions. "Financial institution" shares "money, deposit" with context; "river edge" doesn't. Extensions use related words and semantic similarity.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.corpus import wordnet as wn
from nltk.wsd import lesk
from nltk import word_tokenize

# Ensure NLTK data
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def nltk_lesk_wsd(sentence: str, word: str):
    """Use NLTK's Lesk algorithm for WSD"""
    tokens = word_tokenize(sentence)
    synset = lesk(tokens, word)
    return synset

def simple_lesk(word: str, context: str):
    """Simplified Lesk using WordNet definitions"""
    synsets = wn.synsets(word)
    if not synsets:
        return None

    context_words = set(context.lower().split())
    best_synset = None
    max_overlap = 0

    for synset in synsets:
        # Get definition and examples
        definition = synset.definition()
        examples = ' '.join(synset.examples())
        combined = (definition + ' ' + examples).lower()
        def_words = set(combined.split())

        overlap = len(context_words & def_words)
        if overlap > max_overlap:
            max_overlap = overlap
            best_synset = synset

    return best_synset

if __name__ == "__main__":
    test_cases = [
        ("bank", "I went to the bank to deposit money"),
        ("bank", "We fished by the river bank"),
        ("bat", "The bat flew at night"),
        ("bat", "He hit the ball with a baseball bat"),
        ("plant", "The industrial plant was huge"),
        ("plant", "I watered the plant today")
    ]

    print("Lesk Algorithm for Word Sense Disambiguation\\n")
    print("Using NLTK Lesk:")
    for word, sentence in test_cases:
        synset = nltk_lesk_wsd(sentence, word)
        if synset:
            print(f"  {word:6} in '{sentence[:35]:<35}' → {synset.name()}")
            print(f"         Definition: {synset.definition()}")
        else:
            print(f"  {word:6} → No sense found")
        print()

    # User input
    print("="*70)
    user_word = input("Enter an ambiguous word: ")
    user_sentence = input("Enter a sentence containing that word: ")

    result = nltk_lesk_wsd(user_sentence, user_word)
    if result:
        print(f"\\nSelected sense: {result.name()}")
        print(f"Definition: {result.definition()}")
        if result.examples():
            print(f"Example: {result.examples()[0]}")
    else:
        print("\\nNo sense found. Try another word.")
        '''
    },
    "demo": {
        "inputs": {"word": "bank", "context": "I went to the bank to deposit money"},
        "run": "LeskWSD().disambiguate(word, context)"
    }
}
