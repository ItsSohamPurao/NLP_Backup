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
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag, sent_tokenize
from nltk.chunk import tree2conlltags, ne_chunk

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

def hobbs_style_resolution(text: str):
    """Simplified Hobbs-style pronoun resolution using NLTK"""
    sentences = sent_tokenize(text)
    noun_phrases = []
    resolutions = []

    for sent in sentences:
        tokens = word_tokenize(sent)
        pos_tags = pos_tag(tokens)
        ne_tree = ne_chunk(pos_tags)
        iob_tags = tree2conlltags(ne_tree)

        # Extract noun phrases (potential antecedents)
        for word, pos, ne in iob_tags:
            if pos.startswith('NN') or ne.startswith('B-PERSON') or ne.startswith('B-ORG'):
                if word not in noun_phrases:
                    noun_phrases.append(word)

        # Resolve pronouns using recency heuristic (Hobbs-style)
        pronouns = {'he': 'male', 'she': 'female', 'it': 'neutral', 'they': 'plural'}
        for word, pos in pos_tags:
            if word.lower() in pronouns and pos.startswith('PRP'):
                # Find most recent NP (simplified Hobbs algorithm)
                if noun_phrases:
                    resolutions.append({
                        "pronoun": word.lower(),
                        "antecedent": noun_phrases[-1],
                        "method": "Hobbs-style recency",
                        "sentence": sent
                    })

    return {
        "text": text,
        "noun_phrases": noun_phrases,
        "resolutions": resolutions
    }

def centering_analysis(text: str):
    """Analyze discourse using Centering Theory concepts"""
    sentences = sent_tokenize(text)
    centers = []

    for sent in sentences:
        tokens = word_tokenize(sent)
        pos_tags = pos_tag(tokens)

        # Identify potential center (subject of sentence)
        subject = None
        for i, (word, pos) in enumerate(pos_tags):
            if pos.startswith('NN') or pos.startswith('PRP'):
                subject = word
                break

        centers.append({
            "sentence": sent,
            "center": subject,
            "all_entities": [word for word, pos in pos_tags if pos.startswith('NN')]
        })

    return {
        "text": text,
        "centers": centers,
        "coherence": "high" if len(centers) > 1 and centers[0]["center"] == centers[1]["center"] else "medium"
    }

if __name__ == "__main__":
    print("Anaphora Resolution: Hobbs and Centering\\n")
    print("="*60)

    text = "John bought a car. The car was expensive. He drove it home."

    # Hobbs-style resolution
    print(f"Text: {text}\\n")
    result = hobbs_style_resolution(text)
    print("Noun Phrases:", result['noun_phrases'])
    print("\\nPronoun Resolutions:")
    for res in result['resolutions']:
        print(f"  '{res['pronoun']}' -> {res['antecedent']} (method: {res['method']})")

    # Centering analysis
    print("\\n" + "="*60)
    print("\\nCentering Theory Analysis:")
    cent_result = centering_analysis(text)
    for center in cent_result['centers']:
        print(f"  Sentence: {center['sentence'][:40]}...")
        print(f"    Center: {center['center']}")
        print(f"    Entities: {center['all_entities']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter text for anaphora resolution: ")
    user_result = hobbs_style_resolution(user_text)
    print(f"\\nNoun Phrases: {user_result['noun_phrases']}")
    print("Resolutions:")
    for res in user_result['resolutions']:
        print(f"  {res['pronoun']} -> {res['antecedent']}")
        '''
    },
    "demo": {
        "inputs": {"text": "John bought a car. He drove it home."},
        "run": "hobbs_style_resolution(text)"
    }
}
