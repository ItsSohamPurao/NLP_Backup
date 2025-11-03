CONCEPT = {
    "id": "wsd_supervised",
    "title": "Supervised WSD",
    "summary": "Machine learning approaches to WSD using labeled training data.",
    "tutorial": """
    <h2>Supervised Word Sense Disambiguation</h2>
    <p>Supervised WSD trains classifiers on sense-annotated corpora. Features include context words (bag-of-words, n-grams), collocations, POS tags, and word embeddings. Classifiers range from Naive Bayes, SVM to neural networks (LSTM, BERT).</p>
    <p>Supervised methods achieve high accuracy but require expensive labeled data for each ambiguous word. Semi-supervised and active learning help reduce annotation cost. Modern approaches use contextualized embeddings (ELMo, BERT) which capture sense variation.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag
from nltk.corpus import wordnet as wn
from collections import Counter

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
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

def extract_features(word: str, context: str):
    """Extract features for supervised WSD"""
    tokens = word_tokenize(context.lower())
    pos_tags = pos_tag(tokens)

    # Get index of target word
    try:
        word_idx = tokens.index(word.lower())
    except ValueError:
        word_idx = -1

    # Features
    features = {
        "context_words": set(tokens),
        "pos_before": pos_tags[word_idx-1][1] if word_idx > 0 else None,
        "pos_after": pos_tags[word_idx+1][1] if word_idx < len(pos_tags)-1 else None,
        "word_before": tokens[word_idx-1] if word_idx > 0 else None,
        "word_after": tokens[word_idx+1] if word_idx < len(tokens)-1 else None,
        "bag_of_words": Counter(tokens)
    }

    return features

def classify_sense(word: str, context: str):
    """Classify word sense using features and WordNet overlap"""
    synsets = wn.synsets(word)
    if not synsets:
        return {"error": "Word not found in WordNet"}

    features = extract_features(word, context)
    context_words = features["context_words"]

    # Score each synset by definition overlap
    scores = []
    for synset in synsets:
        definition = synset.definition()
        examples = ' '.join(synset.examples())
        combined = (definition + ' ' + examples).lower()
        def_words = set(combined.split())

        overlap = len(context_words & def_words)

        scores.append({
            "synset": synset.name(),
            "definition": definition,
            "score": overlap,
            "pos": synset.pos()
        })

    # Sort by score
    scores.sort(key=lambda x: x["score"], reverse=True)

    return {
        "word": word,
        "context": context,
        "features_extracted": {
            "pos_before": features["pos_before"],
            "pos_after": features["pos_after"],
            "word_before": features["word_before"],
            "word_after": features["word_after"]
        },
        "selected_sense": scores[0] if scores else None,
        "all_candidates": scores[:3]
    }

if __name__ == "__main__":
    print("Supervised WSD with Feature Extraction\\n")
    print("="*60)

    test_contexts = [
        ("bank", "I need to deposit money at the bank tomorrow"),
        ("bank", "The river bank was muddy and wet after the rain"),
        ("plant", "The industrial plant produces steel"),
        ("plant", "I need to water my plant every day")
    ]

    for word, context in test_contexts:
        print(f"\\nContext: '{context}'")
        result = classify_sense(word, context)

        if "error" not in result:
            selected = result['selected_sense']
            print(f"  Selected sense: {selected['synset']}")
            print(f"  Definition: {selected['definition']}")
            print(f"  Overlap score: {selected['score']}")
            print(f"  Features: pos_before={result['features_extracted']['pos_before']}, word_after={result['features_extracted']['word_after']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("Enter word to disambiguate: ")
    user_context = input("Enter context sentence: ")

    user_result = classify_sense(user_word, user_context)
    if "error" not in user_result and user_result['selected_sense']:
        print(f"\\nSelected sense: {user_result['selected_sense']['synset']}")
        print(f"Definition: {user_result['selected_sense']['definition']}")
        print(f"Score: {user_result['selected_sense']['score']}")
    else:
        print("\\nCould not classify sense")
        '''
    },
    "demo": {
        "inputs": {"word": "bank", "context": "I need to deposit money at the bank"},
        "run": "classify_sense(word, context)"
    }
}
