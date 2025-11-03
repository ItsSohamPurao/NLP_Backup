CONCEPT = {
    "id": "applications_named_entity_recognition",
    "title": "Named Entity Recognition",
    "summary": "Identifying and classifying named entities like persons, organizations, and locations.",
    "tutorial": """
    <h2>Named Entity Recognition (NER)</h2>
    <p>Named Entity Recognition identifies and classifies named entities in text into predefined categories: PERSON, ORGANIZATION, LOCATION, DATE, etc. NER is crucial for information extraction, question answering, and knowledge base construction.</p>
    <p>Approaches include rule-based systems, CRF (Conditional Random Fields), and neural models (BiLSTM-CRF, BERT-based). Challenges include handling entity variations, abbreviations, and ambiguous names.</p>
    """,
    "code": {
        "python": """
# Simple dictionary-based NER
def simple_ner(text: str) -> list:
    entities = {
        "PERSON": ["John", "Mary", "Einstein"],
        "LOCATION": ["Paris", "London", "Tokyo"],
        "ORG": ["Google", "Microsoft", "NASA"]
    }

    found_entities = []
    words = text.split()

    for word in words:
        for entity_type, entity_list in entities.items():
            if word in entity_list:
                found_entities.append((word, entity_type))

    return found_entities

if __name__ == "__main__":
    text = "John visited Paris and works at Google"
    entities = simple_ner(text)

    print(f"Text: {text}")
    print("Entities found:")
    for entity, entity_type in entities:
        print(f"  {entity} -> {entity_type}")
        """
    },
    "demo": {
        "inputs": {"text": "John visited Paris and works at Google"},
        "run": "simple_ner(text)"
    }
}
