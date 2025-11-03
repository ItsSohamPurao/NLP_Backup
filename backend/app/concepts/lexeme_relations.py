CONCEPT = {
    "id": "lexeme_relations",
    "title": "Lexeme Relations",
    "summary": "Semantic relationships between words: synonymy, antonymy, hyponymy, meronymy.",
    "tutorial": """
    <h2>Lexeme Relations</h2>
    <p>Lexeme relations capture semantic connections: <strong>Synonymy</strong> (similar meaning: big/large), <strong>Antonymy</strong> (opposite: hot/cold), <strong>Hyponymy</strong> (is-a: dog is-a animal), <strong>Meronymy</strong> (part-of: wheel part-of car), <strong>Holonymy</strong> (has-a: car has-a wheel).</p>
    <p>These relations enable inference, query expansion in IR, and semantic similarity computation. WordNet organizes vocabulary using these relations.</p>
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

def get_lexeme_relations(word: str, pos=None):
    """Get all lexical relations for a word from WordNet"""
    synsets = wn.synsets(word, pos=pos)

    if not synsets:
        return {"word": word, "error": "Word not found in WordNet"}

    # Use first synset (most common sense)
    synset = synsets[0]

    # Get synonyms (lemmas in same synset)
    synonyms = list(set([l.name() for l in synset.lemmas() if l.name() != word]))

    # Get antonyms
    antonyms = []
    for lemma in synset.lemmas():
        for ant in lemma.antonyms():
            antonyms.append(ant.name())

    # Get hypernyms (is-a relations)
    hypernyms = [h.name().split('.')[0] for h in synset.hypernyms()]

    # Get hyponyms (type-of relations)
    hyponyms = [h.name().split('.')[0] for h in synset.hyponyms()][:5]

    # Get meronyms (part-of relations)
    meronyms = [m.name().split('.')[0] for m in synset.part_meronyms()]

    # Get holonyms (has-part relations)
    holonyms = [h.name().split('.')[0] for h in synset.part_holonyms()]

    return {
        "word": word,
        "synset": synset.name(),
        "definition": synset.definition(),
        "synonyms": synonyms[:5],
        "antonyms": list(set(antonyms)),
        "hypernyms": hypernyms[:5],
        "hyponyms": hyponyms[:5],
        "meronyms": meronyms[:5],
        "holonyms": holonyms[:5]
    }

def explore_relation_chain(word: str, relation: str = "hypernyms"):
    """Explore a chain of lexical relations"""
    synsets = wn.synsets(word, pos=wn.NOUN)
    if not synsets:
        return {"error": "Word not found"}

    synset = synsets[0]
    chain = [word]

    # Follow hypernym chain (generalizations)
    current = synset
    for _ in range(5):
        hypers = current.hypernyms()
        if not hypers:
            break
        current = hypers[0]
        chain.append(current.name().split('.')[0])

    return {
        "word": word,
        "relation_type": relation,
        "chain": chain,
        "description": " -> ".join(chain)
    }

if __name__ == "__main__":
    print("Lexeme Relations with WordNet\\n")
    print("="*60)

    # Example words
    test_words = ["dog", "car", "happy"]

    for word in test_words:
        print(f"\\nRelations for '{word}':")
        relations = get_lexeme_relations(word)

        if "error" not in relations:
            print(f"  Definition: {relations['definition']}")
            print(f"  Synonyms: {relations['synonyms']}")
            print(f"  Antonyms: {relations['antonyms']}")
            print(f"  Hypernyms (is-a): {relations['hypernyms']}")
            print(f"  Hyponyms (types): {relations['hyponyms']}")

    # Hypernym chain
    print("\\n" + "="*60)
    print("\\nHypernym chain for 'dog':")
    chain = explore_relation_chain("dog", "hypernyms")
    print(f"  {chain['description']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("Enter a word to explore its lexeme relations: ")
    user_relations = get_lexeme_relations(user_word)

    if "error" not in user_relations:
        print(f"\\nRelations for '{user_word}':")
        for key, value in user_relations.items():
            if key not in ["word", "synset"]:
                print(f"  {key}: {value}")
    else:
        print(f"  {user_relations['error']}")
        '''
    },
    "demo": {
        "inputs": {"word": "dog"},
        "run": "get_lexeme_relations(word)"
    }
}
