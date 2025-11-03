CONCEPT = {
    "id": "pos_tagging_hmm_viterbi",
    "title": "POS Tagging with HMM (Viterbi)",
    "summary": "Hidden Markov Model with Viterbi decoding for POS tagging.",
    "tutorial": """
    <h2>HMM Viterbi POS Tagging</h2>
    <p>Hidden Markov Models (HMM) model POS tagging as a sequence labeling problem. States are POS tags, observations are words. The Viterbi algorithm finds the most likely tag sequence given transition probabilities P(tag_i|tag_{i-1}) and emission probabilities P(word|tag).</p>
    <p>HMMs are trained on annotated corpora and handle ambiguity through probabilistic inference. They dominated POS tagging in the 1990s-2000s before neural models.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk.tag import HiddenMarkovModelTagger
from nltk.corpus import treebank
from nltk import word_tokenize

# Ensure NLTK data is available
try:
    nltk.data.find('corpora/treebank')
except LookupError:
    nltk.download('treebank', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def train_hmm_tagger():
    """Train HMM tagger on Treebank corpus"""
    # Get training sentences from treebank
    train_sents = treebank.tagged_sents()[:3000]

    # Train HMM tagger
    tagger = HiddenMarkovModelTagger.train(train_sents)
    return tagger

def tag_with_hmm(text: str) -> list:
    """Tag text using HMM with Viterbi decoding"""
    tagger = train_hmm_tagger()
    tokens = word_tokenize(text)
    return tagger.tag(tokens)

# Simple Viterbi implementation for demonstration
def simple_viterbi_demo(words: list) -> list:
    """Toy HMM Viterbi for demonstration purposes"""
    import math

    States = ["N", "V"]  # Noun, Verb
    start = {"N": math.log(0.6), "V": math.log(0.4)}
    trans = {
        "N": {"N": math.log(0.3), "V": math.log(0.7)},
        "V": {"N": math.log(0.8), "V": math.log(0.2)}
    }
    emit = {
        "N": {"dogs": math.log(0.6), "run": math.log(0.1), "fast": math.log(0.3),
              "cat": math.log(0.7), "bird": math.log(0.5)},
        "V": {"dogs": math.log(0.1), "run": math.log(0.8), "fast": math.log(0.1),
              "fly": math.log(0.7), "jump": math.log(0.6)}
    }

    V = [{s: start[s] + emit[s].get(words[0].lower(), -1e9) for s in States}]
    BP = []

    for t in range(1, len(words)):
        V.append({})
        BP.append({})
        for s in States:
            best_s, best_val = None, -1e18
            for sp in States:
                val = V[t-1][sp] + trans[sp][s] + emit[s].get(words[t].lower(), -1e9)
                if val > best_val:
                    best_s, best_val = sp, val
            V[t][s] = best_val
            BP[t-1][s] = best_s

    last_state = max(States, key=lambda s: V[-1][s])
    tags = [last_state]
    for t in range(len(words)-2, -1, -1):
        last_state = BP[t][last_state]
        tags.append(last_state)

    return list(reversed(tags))

if __name__ == "__main__":
    # Demo with toy Viterbi
    print("Toy Viterbi Demo:")
    sent = ["dogs", "run", "fast"]
    tags = simple_viterbi_demo(sent)
    print(f"Words: {sent}")
    print(f"Tags:  {tags}")

    # Real HMM tagging
    print("\\nReal HMM Tagging (trained on Treebank):")
    sentences = [
        "The cat runs fast",
        "Dogs are running in the park"
    ]

    tagger = train_hmm_tagger()
    for sent in sentences:
        tokens = word_tokenize(sent)
        tagged = tagger.tag(tokens)
        print(f"\\n{sent}")
        print(f"  {tagged}")

    # User input
    user_text = input("\\nEnter a sentence to tag with HMM: ")
    result = tag_with_hmm(user_text)
    print("\\nHMM POS tags:")
    for word, tag in result:
        print(f"  {word:15} → {tag}")
        '''
    },
    "demo": {
        "inputs": {"text": "The cat runs fast"},
        "run": "tag_with_hmm(text)"
    }
}
