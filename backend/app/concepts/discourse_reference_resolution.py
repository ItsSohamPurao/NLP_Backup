CONCEPT = {
    "id": "discourse_reference_resolution",
    "title": "Discourse and Reference Resolution",
    "summary": "Resolving references to entities across sentences in discourse.",
    "tutorial": """
    <h2>Discourse and Reference Resolution</h2>
    <p>Reference resolution (also called coreference resolution) identifies which expressions refer to the same entity. Example: "John went to the store. He bought milk." → "He" refers to "John". Types include pronouns (he, she, it), definite descriptions (the president), and proper names.</p>
    <p>Approaches use syntactic constraints (binding theory), semantic compatibility (gender/number agreement), and discourse salience (recent mentions). Neural models now use contextualized embeddings for end-to-end coreference.</p>
    """,
    "code": {
        "python": """
# Simple pronoun resolution using recency
class SimplePronounResolver:
    def __init__(self):
        self.pronouns = {
            "he": {"gender": "male"},
            "she": {"gender": "female"},
            "it": {"gender": "neutral"},
            "they": {"gender": "plural"}
        }
        self.entities = {
            "John": {"gender": "male"},
            "Mary": {"gender": "female"},
            "cat": {"gender": "neutral"},
            "dogs": {"gender": "plural"}
        }

    def resolve(self, text: str) -> list:
        words = text.split()
        resolutions = []
        recent_entities = []

        for word in words:
            word_clean = word.strip(".,!?").lower()

            # Track entities
            if word in self.entities:
                recent_entities.append(word)

            # Resolve pronouns
            if word_clean in self.pronouns:
                pronoun_gender = self.pronouns[word_clean]["gender"]

                # Find most recent compatible entity
                for entity in reversed(recent_entities):
                    if self.entities[entity]["gender"] == pronoun_gender:
                        resolutions.append((word_clean, entity))
                        break

        return resolutions

if __name__ == "__main__":
    text = "John met Mary. He said hello. She smiled."
    resolver = SimplePronounResolver()
    results = resolver.resolve(text)

    print(f"Text: {text}")
    print("Resolutions:")
    for pronoun, antecedent in results:
        print(f"  {pronoun} -> {antecedent}")
        """
    },
    "demo": {
        "inputs": {"text": "John met Mary. He said hello."},
        "run": "SimplePronounResolver().resolve(text)"
    }
}
