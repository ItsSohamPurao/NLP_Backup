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
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag
from nltk.corpus import stopwords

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
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

def classify_speech_act(utterance: str):
    """Classify the speech act type of an utterance"""
    utterance_lower = utterance.lower()
    tokens = word_tokenize(utterance_lower)
    pos_tags = pos_tag(tokens)

    # Question patterns
    if "?" in utterance:
        return {"speech_act": "question", "subtype": "interrogative"}
    if tokens and tokens[0] in ["who", "what", "where", "when", "why", "how", "which", "whom"]:
        return {"speech_act": "question", "subtype": "wh-question"}
    if len(pos_tags) > 0 and pos_tags[0][1] in ["VBP", "VBZ", "VBD", "MD"]:
        return {"speech_act": "question", "subtype": "yes-no question"}

    # Command/request patterns
    imperative_verbs = ["please", "kindly"]
    modal_requests = ["could you", "would you", "can you", "will you"]
    if any(phrase in utterance_lower for phrase in modal_requests):
        return {"speech_act": "request", "subtype": "polite request"}
    if any(word in utterance_lower for word in imperative_verbs) or utterance.endswith("!"):
        return {"speech_act": "command", "subtype": "imperative"}
    if len(pos_tags) > 0 and pos_tags[0][1] == "VB":
        return {"speech_act": "command", "subtype": "direct command"}

    # Default: statement
    return {"speech_act": "statement", "subtype": "declarative"}

def extract_presuppositions(sentence: str):
    """Extract presuppositions from a sentence"""
    sentence_lower = sentence.lower()
    presuppositions = []

    # Factive verbs
    factive_verbs = ["know", "realize", "regret", "aware"]
    for verb in factive_verbs:
        if verb in sentence_lower:
            presuppositions.append(f"Factive presupposition: content after '{verb}' is assumed true")

    # Definite descriptions
    if "the " in sentence_lower:
        presuppositions.append("Existence presupposition: definite description 'the' presupposes existence")

    # Change of state verbs
    change_verbs = ["stop", "continue", "again"]
    for verb in change_verbs:
        if verb in sentence_lower:
            presuppositions.append(f"Change of state presupposition: '{verb}' presupposes prior state")

    return {
        "sentence": sentence,
        "presuppositions": presuppositions if presuppositions else ["No obvious presuppositions detected"]
    }

if __name__ == "__main__":
    print("Pragmatic and Discourse Processing with NLTK\\n")
    print("="*60)

    # Speech act classification
    print("Speech Act Classification:")
    utterances = [
        "What time is it?",
        "Please close the door.",
        "The weather is nice today.",
        "Could you help me?",
        "Close the window!",
        "Is it raining?"
    ]

    for utt in utterances:
        result = classify_speech_act(utt)
        print(f"  '{utt}'")
        print(f"    -> {result['speech_act']} ({result['subtype']})")

    # Presupposition extraction
    print("\\n" + "="*60)
    print("\\nPresupposition Extraction:")

    sentences = [
        "John knows that Mary left.",
        "I regret telling him the secret.",
        "The king of France is bald.",
        "She stopped smoking."
    ]

    for sent in sentences:
        result = extract_presuppositions(sent)
        print(f"\\n  '{sent}'")
        for presup in result['presuppositions']:
            print(f"    - {presup}")

    # User input
    print("\\n" + "="*60)
    user_utterance = input("Enter an utterance to classify: ")
    user_result = classify_speech_act(user_utterance)
    print(f"\\nSpeech Act: {user_result['speech_act']}")
    print(f"Subtype: {user_result['subtype']}")
        '''
    },
    "demo": {
        "inputs": {"utterance": "What time is it?"},
        "run": "classify_speech_act(utterance)"
    }
}
