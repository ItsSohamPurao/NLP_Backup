CONCEPT = {
    "id": "lexical_semantics",
    "title": "Lexical Semantics",
    "summary": "Study of word meanings and relationships between lexical items.",
    "tutorial": """
    <h2>Lexical Semantics</h2>
    <p>Lexical semantics studies word meanings and relationships. Key concepts include: <strong>sense</strong> (meaning of a word in context), <strong>reference</strong> (what a word points to in the world), and <strong>lexical relations</strong> (synonymy, antonymy, hyponymy).</p>
    <p>Computational approaches use resources like WordNet, distributional semantics (word embeddings), and knowledge graphs. Understanding lexical semantics is crucial for WSD, paraphrase detection, and textual entailment.</p>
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

def get_word_senses(word: str, pos=None):
    """Get all senses of a word from WordNet"""
    synsets = wn.synsets(word, pos=pos)

    if not synsets:
        return {"word": word, "senses": [], "message": "No senses found in WordNet"}

    senses = []
    for i, synset in enumerate(synsets, 1):
        sense_info = {
            "sense_number": i,
            "synset": synset.name(),
            "part_of_speech": synset.pos(),
            "definition": synset.definition(),
            "examples": synset.examples(),
            "lemmas": [l.name() for l in synset.lemmas()]
        }
        senses.append(sense_info)

    return {
        "word": word,
        "total_senses": len(senses),
        "senses": senses
    }

def compare_word_similarity(word1: str, word2: str):
    """Compare semantic similarity between two words using WordNet"""
    synsets1 = wn.synsets(word1)
    synsets2 = wn.synsets(word2)

    if not synsets1 or not synsets2:
        return {"error": "One or both words not found in WordNet"}

    # Get most similar synset pair
    max_sim = 0
    best_pair = (None, None)

    for s1 in synsets1[:3]:  # Top 3 senses
        for s2 in synsets2[:3]:
            try:
                sim = s1.path_similarity(s2)
                if sim and sim > max_sim:
                    max_sim = sim
                    best_pair = (s1, s2)
            except:
                continue

    return {
        "word1": word1,
        "word2": word2,
        "similarity_score": round(max_sim, 3) if max_sim else 0,
        "synset1": best_pair[0].name() if best_pair[0] else None,
        "synset2": best_pair[1].name() if best_pair[1] else None
    }

if __name__ == "__main__":
    print("Lexical Semantics with WordNet\\n")
    print("="*60)

    # Example words
    for word in ["bank", "dog", "run"]:
        print(f"\\nSenses of '{word}':")
        result = get_word_senses(word)
        print(f"Total senses: {result['total_senses']}")
        for sense in result['senses'][:3]:  # Show first 3
            print(f"  {sense['sense_number']}. {sense['synset']}: {sense['definition']}")

    # Similarity comparison
    print("\\n" + "="*60)
    pairs = [("dog", "cat"), ("car", "automobile"), ("bank", "river")]
    print("\\nWord Similarity:")
    for w1, w2 in pairs:
        sim = compare_word_similarity(w1, w2)
        print(f"  '{w1}' vs '{w2}': similarity = {sim['similarity_score']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("Enter a word to explore its senses: ")
    user_result = get_word_senses(user_word)
    print(f"\\nSenses of '{user_word}':")
    for sense in user_result.get('senses', []):
        print(f"  {sense['sense_number']}. {sense['definition']}")
        if sense['examples']:
            print(f"     Example: {sense['examples'][0]}")
        '''
    },
    "demo": {
        "inputs": {"word": "bank"},
        "run": "get_word_senses(word)"
    }
}
