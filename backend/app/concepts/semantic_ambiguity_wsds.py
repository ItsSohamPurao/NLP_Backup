CONCEPT = {
    "id": "semantic_ambiguity_wsds",
    "title": "Semantic Ambiguity and Word Sense Disambiguation",
    "summary": "Resolving which meaning of a polysemous word is used in context.",
    "tutorial": """
    <h2>Semantic Ambiguity and Word Sense Disambiguation</h2>
    <p>Semantic ambiguity arises when words have multiple senses. <strong>Word Sense Disambiguation (WSD)</strong> determines which sense is intended in context. Example: "bank" in "river bank" vs "financial bank".</p>
    <p>WSD approaches: (1) Knowledge-based (using dictionaries/WordNet), (2) Supervised (training classifiers on labeled data), (3) Unsupervised (clustering contexts). WSD improves machine translation, information retrieval, and text understanding.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.corpus import wordnet as wn
from nltk import word_tokenize
from nltk.wsd import lesk

# Ensure NLTK data
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def disambiguate_word(word: str, sentence: str):
    """Disambiguate word sense using Lesk algorithm"""
    tokens = word_tokenize(sentence)

    # Use NLTK's Lesk algorithm
    synset = lesk(tokens, word)

    if synset:
        return {
            "word": word,
            "sentence": sentence,
            "selected_sense": synset.name(),
            "definition": synset.definition(),
            "examples": synset.examples()
        }
    else:
        return {
            "word": word,
            "sentence": sentence,
            "selected_sense": "unknown",
            "definition": "Could not disambiguate",
            "examples": []
        }

def demonstrate_ambiguity(word: str):
    """Show all possible senses of an ambiguous word"""
    synsets = wn.synsets(word)

    senses = []
    for i, synset in enumerate(synsets, 1):
        senses.append({
            "sense_id": i,
            "synset": synset.name(),
            "definition": synset.definition(),
            "example": synset.examples()[0] if synset.examples() else "No example"
        })

    return {
        "word": word,
        "total_senses": len(senses),
        "senses": senses
    }

if __name__ == "__main__":
    print("Word Sense Disambiguation with NLTK\\n")
    print("="*60)

    # Demonstrate ambiguity
    ambiguous_word = "bank"
    print(f"All senses of '{ambiguous_word}':")
    result = demonstrate_ambiguity(ambiguous_word)
    for sense in result['senses'][:4]:
        print(f"  {sense['sense_id']}. {sense['definition']}")
        print(f"     Example: {sense['example']}")

    # Disambiguation in context
    print("\\n" + "="*60)
    print("\\nDisambiguation in context:")

    test_sentences = [
        ("bank", "I deposited money at the bank"),
        ("bank", "We walked along the river bank"),
        ("plant", "The industrial plant was huge"),
        ("plant", "I watered my plant today")
    ]

    for word, sentence in test_sentences:
        result = disambiguate_word(word, sentence)
        print(f"\\n  '{sentence}'")
        print(f"    -> {result['selected_sense']}: {result['definition']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("Enter an ambiguous word: ")
    user_sentence = input("Enter a sentence using that word: ")

    user_result = disambiguate_word(user_word, user_sentence)
    print(f"\\nDisambiguation result:")
    print(f"  Selected sense: {user_result['selected_sense']}")
    print(f"  Definition: {user_result['definition']}")
        '''
    },
    "demo": {
        "inputs": {"word": "bank", "sentence": "I deposited money at the bank"},
        "run": "disambiguate_word(word, sentence)"
    }
}
