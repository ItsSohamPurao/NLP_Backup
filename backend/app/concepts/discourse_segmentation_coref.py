CONCEPT = {
    "id": "discourse_segmentation_coref",
    "title": "Discourse Segmentation and Coreference",
    "summary": "Dividing discourse into coherent segments and resolving entity coreferences.",
    "tutorial": """
    <h2>Discourse Segmentation and Coreference</h2>
    <p><strong>Discourse segmentation</strong> divides text into topically coherent segments (e.g., paragraphs, subtopics). Methods use lexical cohesion, cue phrases ("however", "moreover"), and topic modeling. <strong>Coreference resolution</strong> clusters all mentions of the same entity across a document.</p>
    <p>Modern systems use neural models (e.g., end-to-end coreference with BERT) to jointly model mention detection, entity linking, and clustering. Applications include summarization, information extraction, and question answering.</p>
    """,
    "code": {
        "python": """
# Simple coreference clustering
class SimpleCoreference:
    def __init__(self):
        # Coreference rules
        self.aliases = {
            "John": ["John", "he", "him"],
            "Mary": ["Mary", "she", "her"],
            "the cat": ["the cat", "it", "the feline"]
        }

    def resolve_mentions(self, text: str) -> dict:
        # Find which entity each mention refers to
        words = text.lower().split()
        mentions = []

        for i, word in enumerate(words):
            clean_word = word.strip(".,!?")
            for entity, alias_list in self.aliases.items():
                if clean_word in [a.lower() for a in alias_list]:
                    mentions.append({
                        "position": i,
                        "mention": clean_word,
                        "entity": entity
                    })
                    break

        # Group by entity
        clusters = {}
        for mention in mentions:
            entity = mention["entity"]
            if entity not in clusters:
                clusters[entity] = []
            clusters[entity].append(mention["mention"])

        return clusters

if __name__ == "__main__":
    text = "John saw Mary. He waved at her. She smiled."
    coref = SimpleCoreference()
    clusters = coref.resolve_mentions(text)

    print(f"Text: {text}")
    print("\nCoreference Clusters:")
    for entity, mentions in clusters.items():
        print(f"  {entity}: {mentions}")
        """
    },
    "demo": {
        "inputs": {"text": "John saw Mary. He waved at her."},
        "run": "SimpleCoreference().resolve_mentions(text)"
    }
}
