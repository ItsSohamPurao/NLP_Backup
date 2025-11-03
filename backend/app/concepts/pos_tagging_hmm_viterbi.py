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
        "python": """
from typing import List, Dict
import math

# Toy HMM for POS tagging
States = ["N", "V"]  # Noun, Verb
start = {"N": math.log(0.6), "V": math.log(0.4)}
trans = {
    "N": {"N": math.log(0.3), "V": math.log(0.7)},
    "V": {"N": math.log(0.8), "V": math.log(0.2)}
}
emit = {
    "N": {"dogs": math.log(0.6), "run": math.log(0.1), "fast": math.log(0.3)},
    "V": {"dogs": math.log(0.1), "run": math.log(0.8), "fast": math.log(0.1)}
}

def viterbi(words: List[str]) -> List[str]:
    V = [{s: start[s] + emit[s].get(words[0], -1e9) for s in States}]
    BP: List[Dict[str, str]] = []

    for t in range(1, len(words)):
        V.append({})
        BP.append({})
        for s in States:
            best_s, best_val = None, -1e18
            for sp in States:
                val = V[t-1][sp] + trans[sp][s] + emit[s].get(words[t], -1e9)
                if val > best_val:
                    best_s, best_val = sp, val
            V[t][s] = best_val
            BP[t-1][s] = best_s

    # Backtrack
    last_state = max(States, key=lambda s: V[-1][s])
    tags = [last_state]
    for t in range(len(words)-2, -1, -1):
        last_state = BP[t][last_state]
        tags.append(last_state)

    return list(reversed(tags))

if __name__ == "__main__":
    sent = ["dogs", "run", "fast"]
    tags = viterbi(sent)
    print(f"Words: {sent}")
    print(f"Tags:  {tags}")
    print(f"Tagged: {list(zip(sent, tags))}")
        """
    },
    "demo": {
        "inputs": {"sentence": "dogs run fast"},
        "run": "viterbi(sentence.split())"
    }
}
