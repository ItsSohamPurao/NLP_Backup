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
        "python": '''
import nltk
from nltk import word_tokenize, sent_tokenize, pos_tag, ne_chunk
from nltk.chunk import tree2conlltags
from collections import defaultdict

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)
    nltk.download('maxent_ne_chunker', quiet=True)
    nltk.download('maxent_ne_chunker_tab', quiet=True)
    nltk.download('words', quiet=True)

def coreference_resolution(text: str):
    """Coreference resolution using NER and pronoun matching"""
    sentences = sent_tokenize(text)
    entity_clusters = defaultdict(list)
    entities_found = []

    pronoun_map = {
        'he': 'male', 'him': 'male', 'his': 'male',
        'she': 'female', 'her': 'female',
        'it': 'neutral', 'its': 'neutral',
        'they': 'plural', 'them': 'plural', 'their': 'plural'
    }

    for sent in sentences:
        tokens = word_tokenize(sent)
        pos_tags = pos_tag(tokens)
        ne_tree = ne_chunk(pos_tags)
        iob_tags = tree2conlltags(ne_tree)

        # Extract named entities
        for word, pos, ne in iob_tags:
            if ne.startswith('B-PERSON'):
                entities_found.append(word)
                entity_clusters[word].append(word)

        # Link pronouns to entities
        for word, pos in pos_tags:
            word_lower = word.lower()
            if word_lower in pronoun_map and entities_found:
                # Link to most recent entity (simplified)
                recent_entity = entities_found[-1]
                entity_clusters[recent_entity].append(word_lower)

    return {
        "text": text,
        "entities": list(entity_clusters.keys()),
        "coreference_chains": dict(entity_clusters)
    }

def discourse_segmentation(text: str):
    """Simple discourse segmentation by topic shifts"""
    sentences = sent_tokenize(text)
    segments = []
    current_segment = []
    prev_words = set()

    for sent in sentences:
        tokens = word_tokenize(sent.lower())
        words = set([w for w in tokens if w.isalpha() and len(w) > 3])

        # Calculate lexical overlap
        overlap = len(prev_words & words) if prev_words else 1

        if overlap > 0 or not current_segment:
            current_segment.append(sent)
        else:
            # Topic shift detected
            segments.append(current_segment)
            current_segment = [sent]

        prev_words = words

    if current_segment:
        segments.append(current_segment)

    return {
        "text": text,
        "total_segments": len(segments),
        "segments": [" ".join(seg) for seg in segments]
    }

if __name__ == "__main__":
    print("Discourse Segmentation and Coreference\\n")
    print("="*60)

    text = "John saw Mary at the park. He waved at her. She smiled. Later, John went home. He was tired."

    # Coreference resolution
    print(f"Text: {text}\\n")
    coref_result = coreference_resolution(text)
    print("Entities found:", coref_result['entities'])
    print("\\nCoreference Chains:")
    for entity, mentions in coref_result['coreference_chains'].items():
        print(f"  {entity}: {mentions}")

    # Discourse segmentation
    print("\\n" + "="*60)
    seg_result = discourse_segmentation(text)
    print(f"\\nDiscourse Segments: {seg_result['total_segments']}")
    for i, segment in enumerate(seg_result['segments'], 1):
        print(f"  Segment {i}: {segment[:60]}...")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text for coreference resolution: ")
    user_result = coreference_resolution(user_text)
    print(f"\\nEntities: {user_result['entities']}")
    print("Coreference Chains:")
    for entity, mentions in user_result['coreference_chains'].items():
        print(f"  {entity}: {mentions}")
        '''
    },
    "demo": {
        "inputs": {"text": "John saw Mary. He waved at her. She smiled."},
        "run": "coreference_resolution(text)"
    }
}
