CONCEPT = {
    "id": "anaphora_hobbs_centering",
    "title": "Anaphora Resolution: Hobbs and Centering",
    "summary": "Algorithms for resolving anaphoric references using syntax and discourse structure.",
    "tutorial": """
    <h2>Anaphora Resolution: Hobbs and Centering</h2>
    <p><strong>Hobbs algorithm</strong> (1978) uses parse trees to find pronoun antecedents via a breadth-first search through syntactic structure, preferring subjects and recent mentions. <strong>Centering Theory</strong> models discourse coherence through entity salience: each utterance has a "center" (most salient entity) and pronouns typically refer to centers.</p>
    <p>Centering transitions (Continue, Retain, Shift) predict coherence. These theories inform modern coreference systems and discourse modeling.</p>
    """,
    "code": {
        "python": """
# Simplified Hobbs-style algorithm (without full parsing)
class SimpleHobbsResolver:
    def __init__(self):
        # Simplified: track noun phrases in reverse order
        self.noun_phrases = []

    def extract_nps(self, sentence: str) -> list:
        # Simplified NP extraction (capitalized words and common nouns)
        import re
        words = sentence.split()
        nps = []

        for word in words:
            clean = re.sub(r'[^\\w]', '', word)
            if clean and (clean[0].isupper() or clean.lower() in ["cat", "dog", "car", "book"]):
                nps.append(clean)

        return nps

    def resolve_pronoun(self, pronoun: str, context_sentences: list) -> str:
        # Build list of candidate NPs in reverse order
        candidates = []
        for sent in reversed(context_sentences):
            candidates.extend(reversed(self.extract_nps(sent)))

        # Return first candidate (most recent)
        return candidates[0] if candidates else "UNKNOWN"

if __name__ == "__main__":
    sentences = [
        "John bought a car.",
        "The car was expensive.",
        "He drove it home."
    ]

    resolver = SimpleHobbsResolver()

    # Resolve "He" and "it"
    he_ref = resolver.resolve_pronoun("He", sentences[:2])
    it_ref = resolver.resolve_pronoun("it", sentences[:3])

    print(f"'He' in sentence 3 refers to: {he_ref}")
    print(f"'it' in sentence 3 refers to: {it_ref}")
        """
    },
    "demo": {
        "inputs": {"sentences": "John bought a car. He drove it home."},
        "run": "SimpleHobbsResolver().resolve_pronoun('He', sentences.split('.'))"
    }
}
