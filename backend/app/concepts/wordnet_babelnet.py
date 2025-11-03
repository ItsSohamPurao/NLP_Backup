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
        "python": """
# Simplified WordNet-style structure
class SimpleWordNet:
    def __init__(self):
        # Synsets with words and relations
        self.synsets = {
            "dog_n_1": {
                "words": ["dog", "canine"],
                "definition": "domesticated carnivorous mammal",
                "hypernyms": ["mammal_n_1"],
                "hyponyms": ["puppy_n_1", "terrier_n_1"]
            },
            "cat_n_1": {
                "words": ["cat", "feline"],
                "definition": "small domesticated carnivore",
                "hypernyms": ["mammal_n_1"],
                "hyponyms": ["kitten_n_1"]
            },
            "mammal_n_1": {
                "words": ["mammal"],
                "definition": "warm-blooded vertebrate",
                "hypernyms": ["animal_n_1"],
                "hyponyms": ["dog_n_1", "cat_n_1"]
            }
        }

    def get_synset(self, synset_id: str) -> dict:
        return self.synsets.get(synset_id, {})

    def get_hypernyms(self, synset_id: str) -> list:
        synset = self.get_synset(synset_id)
        return synset.get("hypernyms", [])

if __name__ == "__main__":
    wn = SimpleWordNet()
    synset = "dog_n_1"

    info = wn.get_synset(synset)
    print(f"Synset: {synset}")
    print(f"  Words: {info.get('words')}")
    print(f"  Definition: {info.get('definition')}")
    print(f"  Hypernyms: {info.get('hypernyms')}")
        """
    },
    "demo": {
        "inputs": {"synset": "dog_n_1"},
        "run": "SimpleWordNet().get_synset(synset)"
    }
}
