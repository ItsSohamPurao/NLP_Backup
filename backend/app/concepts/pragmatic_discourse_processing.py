CONCEPT = {
    "id": "pragmatic_discourse_processing",
    "title": "Pragmatic and Discourse Processing",
    "summary": "Understanding language beyond literal meaning using context and world knowledge.",
    "tutorial": """
    <h2>Pragmatic and Discourse Processing</h2>
    <p>Pragmatics studies how context influences meaning beyond literal interpretation. Key concepts: <strong>speech acts</strong> (requests, promises), <strong>implicature</strong> (implied meaning), <strong>presupposition</strong> (assumed background). Discourse processing analyzes multi-sentence text structure and coherence.</p>
    <p>Computational approaches handle reference resolution (pronoun antecedents), discourse relation classification (cause, contrast), and coherence modeling. Essential for dialogue systems, summarization, and question answering.</p>
    """,
    "code": {
        "python": """
# Simple speech act classifier
class SpeechActClassifier:
    def __init__(self):
        self.patterns = {
            "question": ["?", "who", "what", "where", "when", "why", "how"],
            "command": ["please", "could you", "would you", "!"],
            "statement": ["."]
        }

    def classify(self, utterance: str) -> str:
        utterance_lower = utterance.lower()

        # Check for question
        if "?" in utterance or any(w in utterance_lower.split()[:2] for w in ["who", "what", "where", "when", "why", "how"]):
            return "question"

        # Check for command/request
        if any(phrase in utterance_lower for phrase in ["please", "could you", "would you"]) or utterance.endswith("!"):
            return "command"

        # Default: statement
        return "statement"

if __name__ == "__main__":
    utterances = [
        "What time is it?",
        "Please close the door.",
        "The weather is nice today.",
        "Could you help me?"
    ]

    classifier = SpeechActClassifier()
    for utt in utterances:
        act = classifier.classify(utt)
        print(f"'{utt}' -> {act}")
        """
    },
    "demo": {
        "inputs": {"utterance": "What time is it?"},
        "run": "SpeechActClassifier().classify(utterance)"
    }
}
