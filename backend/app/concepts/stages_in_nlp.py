CONCEPT = {
    "id": "stages_in_nlp",
    "title": "Stages in NLP Pipeline",
    "summary": "Sequential processing stages from raw text to semantic understanding.",
    "tutorial": """
    <h2>Stages in NLP Pipeline</h2>
    <p>NLP processing typically follows a multi-stage pipeline: (1) Text acquisition and preprocessing, (2) Tokenization and normalization, (3) Morphological analysis (stemming/lemmatization), (4) Part-of-speech tagging, (5) Syntactic parsing, (6) Semantic analysis, and (7) Pragmatic/discourse analysis.</p>
    <p>Each stage builds on the previous, transforming raw text into structured representations that capture linguistic information at different levels.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, sent_tokenize, pos_tag, ne_chunk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.tree import Tree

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
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)

def nlp_pipeline(text: str) -> dict:
    """Complete NLP pipeline demonstrating all stages"""

    # Stage 1: Text acquisition and preprocessing
    preprocessed = text.strip()

    # Stage 2: Sentence tokenization
    sentences = sent_tokenize(preprocessed)

    # Stage 3: Word tokenization
    tokens = word_tokenize(preprocessed)

    # Stage 4: Normalization (lowercase, remove stopwords)
    try:
        stop_words = set(stopwords.words('english'))
    except:
        stop_words = set(['the', 'a', 'an', 'in', 'of', 'to', 'for', 'is', 'was'])

    normalized = [t.lower() for t in tokens if t.isalpha()]
    filtered = [t for t in normalized if t not in stop_words]

    # Stage 5: Morphological analysis
    stemmer = PorterStemmer()
    lemmatizer = WordNetLemmatizer()

    stemmed = [stemmer.stem(t) for t in filtered]
    lemmatized = [lemmatizer.lemmatize(t) for t in filtered]

    # Stage 6: Part-of-speech tagging
    pos_tags = pos_tag(tokens)

    # Stage 7: Named Entity Recognition
    ne_tree = ne_chunk(pos_tags)
    entities = []
    for subtree in ne_tree:
        if isinstance(subtree, Tree):
            entity_name = " ".join(word for word, tag in subtree.leaves())
            entity_type = subtree.label()
            entities.append({"name": entity_name, "type": entity_type})

    return {
        "stage_1_preprocessing": preprocessed,
        "stage_2_sentences": sentences,
        "stage_3_tokens": tokens[:10],  # First 10 for brevity
        "stage_4_normalized": filtered[:10],
        "stage_5_stemmed": stemmed[:10],
        "stage_5_lemmatized": lemmatized[:10],
        "stage_6_pos_tags": pos_tags[:10],
        "stage_7_entities": entities,
        "pipeline_summary": {
            "total_sentences": len(sentences),
            "total_tokens": len(tokens),
            "unique_tokens": len(set(normalized)),
            "entities_found": len(entities)
        }
    }

def simple_pipeline(text: str) -> dict:
    """Simplified pipeline for basic analysis"""
    tokens = word_tokenize(text)
    pos_tags = pos_tag(tokens)

    return {
        "original": text,
        "tokens": tokens,
        "pos_tags": pos_tags,
        "token_count": len(tokens)
    }

if __name__ == "__main__":
    print("NLP Pipeline Stages Demo\\n")
    print("="*60)

    sample_text = """
    Natural Language Processing is a fascinating field. John Smith works at Google in California.
    He develops machine learning models for text analysis. The company invests heavily in AI research.
    """

    print("Sample text:")
    print(sample_text.strip())
    print("\\n" + "="*60)

    # Run full pipeline
    result = nlp_pipeline(sample_text)

    print("\\nStage 1 - Preprocessing:")
    print(f"   {result['stage_1_preprocessing'][:80]}...")

    print(f"\\nStage 2 - Sentence Tokenization:")
    print(f"   Found {result['pipeline_summary']['total_sentences']} sentences")
    for i, sent in enumerate(result['stage_2_sentences'][:2], 1):
        print(f"   {i}. {sent.strip()}")

    print(f"\\nStage 3 - Word Tokenization:")
    print(f"   {result['stage_3_tokens']}")

    print(f"\\nStage 4 - Normalization (stopword removal):")
    print(f"   {result['stage_4_normalized']}")

    print(f"\\nStage 5a - Stemming:")
    print(f"   {result['stage_5_stemmed']}")

    print(f"\\nStage 5b - Lemmatization:")
    print(f"   {result['stage_5_lemmatized']}")

    print(f"\\nStage 6 - POS Tagging:")
    for word, tag in result['stage_6_pos_tags']:
        print(f"   {word}/{tag}", end=" ")
    print()

    print(f"\\nStage 7 - Named Entity Recognition:")
    for entity in result['stage_7_entities']:
        print(f"   {entity['name']} ({entity['type']})")

    print("\\n" + "="*60)
    print("\\nPipeline Summary:")
    print(f"   Total sentences: {result['pipeline_summary']['total_sentences']}")
    print(f"   Total tokens: {result['pipeline_summary']['total_tokens']}")
    print(f"   Unique tokens: {result['pipeline_summary']['unique_tokens']}")
    print(f"   Entities found: {result['pipeline_summary']['entities_found']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("\\nEnter text to process through NLP pipeline: ")
    user_result = simple_pipeline(user_text)
    print(f"\\nTokens: {user_result['tokens']}")
    print(f"POS tags: {user_result['pos_tags']}")
        '''
    },
    "demo": {
        "inputs": {"text": "Hello, world! This is NLP."},
        "run": "nlp_pipeline(text)"
    }
}
