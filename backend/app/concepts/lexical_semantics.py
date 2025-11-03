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
        "python": """
# Simple lexical semantics representation
class SimpleLexicon:
    def __init__(self):
        self.senses = {
            "bank": [
                {"id": "bank_n_1", "definition": "financial institution", "examples": ["I went to the bank"]},
                {"id": "bank_n_2", "definition": "river edge", "examples": ["river bank"]}
            ],
            "bat": [
                {"id": "bat_n_1", "definition": "flying mammal", "examples": ["The bat flew"]},
                {"id": "bat_n_2", "definition": "sports equipment", "examples": ["cricket bat"]}
            ]
        }

    def get_senses(self, word: str) -> list:
        return self.senses.get(word.lower(), [])

if __name__ == "__main__":
    lexicon = SimpleLexicon()

    for word in ["bank", "bat"]:
        print(f"\n'{word}' senses:")
        for sense in lexicon.get_senses(word):
            print(f"  {sense['id']}: {sense['definition']}")
        """
    },
    "demo": {
        "inputs": {"word": "bank"},
        "run": "SimpleLexicon().get_senses(word)"
    }
}
