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
        "python": """
# Simplified Lesk algorithm
class LeskWSD:
    def __init__(self):
        self.definitions = {
            "bank": [
                {"sense": "bank_financial", "definition": "institution for money deposit loan account"},
                {"sense": "bank_river", "definition": "edge of river water shore"}
            ],
            "bat": [
                {"sense": "bat_animal", "definition": "flying mammal nocturnal wings"},
                {"sense": "bat_sports", "definition": "equipment for hitting ball cricket baseball"}
            ]
        }

    def compute_overlap(self, definition: str, context: str) -> int:
        def_words = set(definition.lower().split())
        ctx_words = set(context.lower().split())
        return len(def_words & ctx_words)

    def disambiguate(self, word: str, context: str) -> str:
        if word.lower() not in self.definitions:
            return "unknown_word"

        best_sense = None
        max_overlap = 0

        for sense_info in self.definitions[word.lower()]:
            overlap = self.compute_overlap(sense_info["definition"], context)
            if overlap > max_overlap:
                max_overlap = overlap
                best_sense = sense_info["sense"]

        return best_sense if best_sense else "unknown_sense"

if __name__ == "__main__":
    lesk = LeskWSD()

    test_cases = [
        ("bank", "I went to the bank to deposit money"),
        ("bank", "We fished by the river bank"),
        ("bat", "The bat flew at night"),
        ("bat", "He hit the ball with a bat")
    ]

    for word, context in test_cases:
        sense = lesk.disambiguate(word, context)
        print(f"'{word}' in '{context[:30]}...' -> {sense}")
        """
    },
    "demo": {
        "inputs": {"word": "bank", "context": "I went to the bank to deposit money"},
        "run": "LeskWSD().disambiguate(word, context)"
    }
}
