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
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag, ne_chunk
from nltk.tree import Tree

# Ensure NLTK data is available
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('maxent_ne_chunker', quiet=True)
    nltk.download('words', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def extract_named_entities(text: str) -> list:
    """Extract named entities using NLTK's NE chunker"""
    # Tokenize and POS tag
    tokens = word_tokenize(text)
    pos_tags = pos_tag(tokens)

    # Named entity chunking
    ne_tree = ne_chunk(pos_tags)

    # Extract entities
    entities = []
    for subtree in ne_tree:
        if isinstance(subtree, Tree):
            entity_name = " ".join([word for word, tag in subtree.leaves()])
            entity_type = subtree.label()
            entities.append((entity_name, entity_type))

    return entities

def extract_entities_detailed(text: str) -> dict:
    """Extract entities with detailed breakdown"""
    tokens = word_tokenize(text)
    pos_tags = pos_tag(tokens)
    ne_tree = ne_chunk(pos_tags)

    entities = []
    for subtree in ne_tree:
        if isinstance(subtree, Tree):
            entity_name = " ".join([word for word, tag in subtree.leaves()])
            entity_type = subtree.label()
            pos_tags_in_entity = [tag for word, tag in subtree.leaves()]
            entities.append({
                'text': entity_name,
                'type': entity_type,
                'pos_tags': pos_tags_in_entity
            })

    return {
        'text': text,
        'entities': entities,
        'ne_tree': ne_tree
    }

if __name__ == "__main__":
    texts = [
        "John visited Paris and works at Google",
        "Apple Inc. is headquartered in Cupertino, California",
        "Barack Obama was the president of the United States",
        "Microsoft was founded by Bill Gates in Seattle"
    ]

    print("Named Entity Recognition using NLTK\\n")
    for text in texts:
        entities = extract_named_entities(text)
        print(f"Text: {text}")
        if entities:
            print("Entities found:")
            for entity_name, entity_type in entities:
                print(f"  {entity_name:25} → {entity_type}")
        else:
            print("  No entities found")
        print()

    # Detailed analysis
    print("="*60)
    print("Detailed Analysis\\n")
    result = extract_entities_detailed(texts[0])
    print(f"Text: {result['text']}")
    print("\\nEntities:")
    for ent in result['entities']:
        print(f"  {ent['text']:20} | Type: {ent['type']:10} | POS: {ent['pos_tags']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text to extract named entities: ")
    entities = extract_named_entities(user_text)
    print("\\nNamed Entities:")
    if entities:
        for entity_name, entity_type in entities:
            print(f"  {entity_name:25} → {entity_type}")
    else:
        print("  No named entities found")
        '''
    },
    "demo": {
        "inputs": {"text": "John visited Paris and works at Google"},
        "run": "extract_named_entities(text)"
    }
}
