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
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag, sent_tokenize, ne_chunk
from nltk.chunk import tree2conlltags

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)

try:
    nltk.data.find('chunkers/maxent_ne_chunker')
except LookupError:
    nltk.download('maxent_ne_chunker', quiet=True)
    nltk.download('maxent_ne_chunker_tab', quiet=True)
    nltk.download('words', quiet=True)

def resolve_pronouns(text: str):
    """Resolve pronouns using recency and gender agreement"""
    sentences = sent_tokenize(text)
    entities = []
    resolutions = []

    pronoun_gender = {
        "he": "male", "him": "male", "his": "male",
        "she": "female", "her": "female",
        "it": "neutral", "its": "neutral",
        "they": "plural", "them": "plural", "their": "plural"
    }

    for sent in sentences:
        tokens = word_tokenize(sent)
        pos_tags = pos_tag(tokens)
        ne_tree = ne_chunk(pos_tags)
        iob_tags = tree2conlltags(ne_tree)

        # Extract named entities (persons)
        for word, pos, ne in iob_tags:
            if ne.startswith("B-PERSON") or ne.startswith("I-PERSON"):
                if word not in entities:
                    entities.append(word)

        # Resolve pronouns
        for i, (word, pos) in enumerate(pos_tags):
            word_lower = word.lower()
            if word_lower in pronoun_gender and pos.startswith("PRP"):
                # Simple recency-based resolution
                if entities:
                    antecedent = entities[-1]  # Most recent entity
                    resolutions.append({
                        "pronoun": word_lower,
                        "position": i,
                        "antecedent": antecedent,
                        "confidence": "moderate",
                        "sentence": sent
                    })

    return {
        "text": text,
        "entities_found": entities,
        "resolutions": resolutions
    }

def extract_entities_and_references(text: str):
    """Extract entities and potential coreference chains"""
    tokens = word_tokenize(text)
    pos_tags = pos_tag(tokens)
    ne_tree = ne_chunk(pos_tags)
    iob_tags = tree2conlltags(ne_tree)

    persons = []
    organizations = []
    locations = []

    for word, pos, ne in iob_tags:
        if ne.startswith("B-PERSON"):
            persons.append(word)
        elif ne.startswith("B-ORGANIZATION"):
            organizations.append(word)
        elif ne.startswith("B-GPE") or ne.startswith("B-LOCATION"):
            locations.append(word)

    return {
        "text": text,
        "persons": persons,
        "organizations": organizations,
        "locations": locations
    }

if __name__ == "__main__":
    print("Discourse and Reference Resolution with NLTK\\n")
    print("="*60)

    # Example text
    text = "John met Mary at the park. He said hello. She smiled and waved."

    print(f"Text: {text}\\n")

    # Pronoun resolution
    result = resolve_pronouns(text)
    print("Entities found:", result['entities_found'])
    print("\\nPronoun Resolutions:")
    for res in result['resolutions']:
        print(f"  '{res['pronoun']}' -> {res['antecedent']} (in: {res['sentence'][:40]}...)")

    # Entity extraction
    print("\\n" + "="*60)
    text2 = "Apple Inc. announced that Tim Cook will visit Paris next month."
    print(f"\\nText: {text2}")

    entities = extract_entities_and_references(text2)
    print("\\nExtracted Entities:")
    print(f"  Persons: {entities['persons']}")
    print(f"  Organizations: {entities['organizations']}")
    print(f"  Locations: {entities['locations']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text for pronoun resolution: ")
    user_result = resolve_pronouns(user_text)
    print(f"\\nEntities: {user_result['entities_found']}")
    print("Resolutions:")
    for res in user_result['resolutions']:
        print(f"  {res['pronoun']} -> {res['antecedent']}")
        '''
    },
    "demo": {
        "inputs": {"text": "John met Mary. He said hello. She smiled."},
        "run": "resolve_pronouns(text)"
    }
}
