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
        "python": """
# Simple lexeme relations database
class LexemeRelations:
    def __init__(self):
        self.relations = {
            "synonyms": {
                "big": ["large", "huge", "enormous"],
                "small": ["tiny", "little", "minute"]
            },
            "antonyms": {
                "hot": ["cold"], "big": ["small"],
                "happy": ["sad"], "good": ["bad"]
            },
            "hypernyms": {
                "dog": "animal", "cat": "animal",
                "rose": "flower", "oak": "tree"
            },
            "meronyms": {
                "wheel": "car", "page": "book",
                "finger": "hand"
            }
        }

    def get_relation(self, word: str, relation_type: str) -> list:
        relation_dict = self.relations.get(relation_type, {})
        result = relation_dict.get(word.lower(), [])
        return result if isinstance(result, list) else [result]

if __name__ == "__main__":
    lex = LexemeRelations()

    print("Synonyms of 'big':", lex.get_relation("big", "synonyms"))
    print("Antonyms of 'hot':", lex.get_relation("hot", "antonyms"))
    print("Hypernym of 'dog':", lex.get_relation("dog", "hypernyms"))
    print("Meronym of 'wheel':", lex.get_relation("wheel", "meronyms"))
        """
    },
    "demo": {
        "inputs": {"word": "big", "relation": "synonyms"},
        "run": "LexemeRelations().get_relation(word, relation)"
    }
}
