CONCEPT = {
    "id": "wordnet_babelnet",
    "title": "WordNet and BabelNet",
    "summary": "Lexical databases organizing words by semantic relations.",
    "tutorial": """
    <h2>WordNet and BabelNet</h2>
    <p><strong>WordNet</strong> is a lexical database where words are grouped into synsets (sets of synonyms) connected by semantic relations: hypernymy (is-a), meronymy (part-of), antonymy (opposite). It's widely used in NLP for WSD, similarity computation, and semantic reasoning.</p>
    <p><strong>BabelNet</strong> extends WordNet multilingually, integrating Wikipedia, WordNet, and other resources. It covers 500+ languages and enables cross-lingual semantic tasks.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.corpus import wordnet as wn

# Ensure NLTK data
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

def explore_wordnet(word: str):
    """Explore WordNet synsets for a word"""
    synsets = wn.synsets(word)
    results = []

    for synset in synsets:
        info = {
            'synset': synset.name(),
            'definition': synset.definition(),
            'examples': synset.examples(),
            'lemmas': [l.name() for l in synset.lemmas()],
            'hypernyms': [h.name() for h in synset.hypernyms()],
            'hyponyms': [h.name() for h in synset.hyponyms()][:3]
        }
        results.append(info)

    return results

def get_relations(word: str, pos=None):
    """Get lexical relations for a word"""
    synsets = wn.synsets(word, pos=pos)
    if not synsets:
        return None

    synset = synsets[0]
    return {
        'word': word,
        'synset': synset.name(),
        'definition': synset.definition(),
        'synonyms': list(set([l.name() for l in synset.lemmas()])),
        'antonyms': list(set([a.name() for l in synset.lemmas()
                             for a in l.antonyms()])),
        'hypernyms': [h.name() for h in synset.hypernyms()],
        'hyponyms': [h.name() for h in synset.hyponyms()][:5],
        'meronyms': [m.name() for m in synset.part_meronyms()][:5],
        'holonyms': [h.name() for h in synset.part_holonyms()][:5]
    }

if __name__ == "__main__":
    print("WordNet Explorer\\n")

    # Example words
    words = ["dog", "computer", "run"]

    for word in words:
        print(f"="*60)
        print(f"Word: {word}")
        synsets = explore_wordnet(word)
        print(f"Found {len(synsets)} synsets:\\n")

        for i, info in enumerate(synsets[:3], 1):
            print(f"{i}. {info['synset']}")
            print(f"   Definition: {info['definition']}")
            if info['examples']:
                print(f"   Example: {info['examples'][0]}")
            print()

    # Detailed relations
    print("="*60)
    print("\\nLexical Relations for 'dog':")
    relations = get_relations("dog", pos=wn.NOUN)
    if relations:
        print(f"Definition: {relations['definition']}")
        print(f"Synonyms: {relations['synonyms']}")
        print(f"Hypernyms (is-a): {relations['hypernyms']}")
        print(f"Hyponyms (types): {relations['hyponyms']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("Enter a word to explore in WordNet: ")
    user_synsets = explore_wordnet(user_word)

    if user_synsets:
        print(f"\\nFound {len(user_synsets)} sense(s) of '{user_word}':\\n")
        for i, info in enumerate(user_synsets, 1):
            print(f"{i}. {info['synset']}")
            print(f"   {info['definition']}")
            if info['examples']:
                print(f"   Example: {info['examples'][0]}")
            print()
    else:
        print(f"\\nNo WordNet entry for '{user_word}'")
        '''
    },
    "demo": {
        "inputs": {"synset": "dog_n_1"},
        "run": "SimpleWordNet().get_synset(synset)"
    }
}
