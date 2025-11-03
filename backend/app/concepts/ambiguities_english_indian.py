CONCEPT = {
    "id": "ambiguities_english_indian",
    "title": "Ambiguities in English and Indian Languages",
    "summary": "Types of linguistic ambiguity: lexical, syntactic, and semantic.",
    "tutorial": """
    <h2>Ambiguities in Language</h2>
    <p>Ambiguity is a core challenge in NLP. <strong>Lexical ambiguity</strong> occurs when a word has multiple meanings (bank = financial institution or river edge). <strong>Syntactic ambiguity</strong> arises from multiple parse trees ("I saw the man with the telescope"). <strong>Semantic ambiguity</strong> involves meaning interpretation.</p>
    <p>Indian languages add complexity with code-mixing (Hindi-English), rich morphology, and free word order. Context and world knowledge are essential for disambiguation.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag
from nltk.corpus import wordnet as wn

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)
    nltk.download('wordnet', quiet=True)

# Lexicon with ambiguous words
lexicon = {
    "bank": ["financial institution", "river edge", "to tilt"],
    "bat": ["flying mammal", "sports equipment"],
    "light": ["illumination", "not heavy", "to ignite"],
    "saw": ["cutting tool", "past tense of see"],
    "lead": ["metal element", "to guide"],
    "rock": ["stone", "music genre", "to sway"]
}

def identify_ambiguity(word: str) -> dict:
    """Identify lexical ambiguity using WordNet"""
    synsets = wn.synsets(word.lower())

    if not synsets:
        # Fallback to manual lexicon
        meanings = lexicon.get(word.lower(), ["No ambiguity found"])
        return {
            "word": word,
            "is_ambiguous": len(meanings) > 1,
            "num_meanings": len(meanings),
            "meanings": meanings,
            "source": "manual_lexicon"
        }

    meanings = []
    for synset in synsets:
        meanings.append({
            "synset": synset.name(),
            "definition": synset.definition(),
            "pos": synset.pos()
        })

    return {
        "word": word,
        "is_ambiguous": len(meanings) > 1,
        "num_meanings": len(meanings),
        "meanings": meanings[:5],  # Top 5 meanings
        "source": "wordnet"
    }

def detect_syntactic_ambiguity(sentence: str) -> dict:
    """Detect potential syntactic ambiguity using POS tagging"""
    tokens = word_tokenize(sentence)
    pos_tags = pos_tag(tokens)

    # Check for ambiguous patterns
    ambiguous_patterns = []

    # Pattern 1: Prepositional phrase attachment
    # "I saw the man with the telescope"
    for i in range(len(pos_tags) - 2):
        if pos_tags[i][1].startswith('VB') and pos_tags[i+1][1].startswith('NN'):
            # Look for preposition after noun
            for j in range(i+2, min(i+5, len(pos_tags))):
                if pos_tags[j][1] == 'IN':
                    ambiguous_patterns.append({
                        "type": "prepositional_attachment",
                        "phrase": " ".join([t[0] for t in pos_tags[i:j+3]]),
                        "description": "PP can attach to verb or noun"
                    })

    # Pattern 2: Coordination ambiguity
    # "old men and women"
    for i in range(len(pos_tags) - 2):
        if pos_tags[i][1].startswith('JJ') and pos_tags[i+1][1].startswith('NN') and pos_tags[i+2][0].lower() in ['and', 'or']:
            ambiguous_patterns.append({
                "type": "coordination",
                "phrase": " ".join([t[0] for t in pos_tags[i:min(i+4, len(pos_tags))]]),
                "description": "Adjective scope ambiguity"
            })

    return {
        "sentence": sentence,
        "has_ambiguity": len(ambiguous_patterns) > 0,
        "ambiguous_patterns": ambiguous_patterns,
        "pos_tags": pos_tags
    }

if __name__ == "__main__":
    print("Ambiguity Detection Demo\\n")
    print("="*60)

    # Lexical ambiguity
    print("1. Lexical Ambiguity:\\n")
    test_words = ["bank", "bat", "light", "saw"]

    for word in test_words:
        result = identify_ambiguity(word)
        print(f"Word: '{word}'")
        print(f"   Ambiguous: {result['is_ambiguous']}")
        print(f"   Meanings: {result['num_meanings']}")
        if result['source'] == 'wordnet':
            for meaning in result['meanings'][:3]:
                print(f"      - {meaning['definition']} ({meaning['pos']})")
        else:
            for meaning in result['meanings']:
                print(f"      - {meaning}")
        print()

    # Syntactic ambiguity
    print("\\n2. Syntactic Ambiguity:\\n")
    ambiguous_sentences = [
        "I saw the man with the telescope",
        "Old men and women gathered at the park",
        "Visiting relatives can be boring"
    ]

    for sent in ambiguous_sentences:
        result = detect_syntactic_ambiguity(sent)
        print(f"Sentence: {sent}")
        print(f"   Has ambiguity: {result['has_ambiguity']}")
        if result['ambiguous_patterns']:
            for pattern in result['ambiguous_patterns']:
                print(f"      Type: {pattern['type']}")
                print(f"      Description: {pattern['description']}")
        print()

    # User input
    print("="*60)
    user_word = input("\\nEnter a word to check for ambiguity: ")
    user_result = identify_ambiguity(user_word)
    print(f"\\nWord: {user_result['word']}")
    print(f"Is ambiguous: {user_result['is_ambiguous']}")
    print(f"Number of meanings: {user_result['num_meanings']}")
        '''
    },
    "demo": {
        "inputs": {"word": "bank"},
        "run": "identify_ambiguity(word)"
    }
}
