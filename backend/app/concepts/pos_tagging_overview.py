CONCEPT = {
    "id": "pos_tagging_overview",
    "title": "POS Tagging Overview",
    "summary": "Assigning part-of-speech tags to words in context.",
    "tutorial": """
    <h2>Part-of-Speech (POS) Tagging</h2>
    <p>POS tagging assigns grammatical categories (noun, verb, adjective, etc.) to each word in a sentence. This is crucial for parsing, information extraction, and semantic analysis. Tags like NN (noun), VB (verb), JJ (adjective) follow tagsets like Penn Treebank.</p>
    <p>Challenges include handling ambiguity ("book" can be noun or verb) and unknown words. Approaches range from rule-based to statistical (HMM, CRF) to neural models (BiLSTM).</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import pos_tag, word_tokenize

# Ensure NLTK data is available
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

def pos_tag_text(text: str) -> list:
    """POS tag text using NLTK's default tagger"""
    tokens = word_tokenize(text)
    return pos_tag(tokens)

def explain_tags(tagged: list) -> str:
    """Provide human-readable explanations for tags"""
    tag_meanings = {
        'NN': 'Noun, singular',
        'NNS': 'Noun, plural',
        'VB': 'Verb, base form',
        'VBD': 'Verb, past tense',
        'VBG': 'Verb, gerund/present participle',
        'VBZ': 'Verb, 3rd person singular present',
        'JJ': 'Adjective',
        'DT': 'Determiner',
        'IN': 'Preposition or subordinating conjunction',
        'RB': 'Adverb',
        'PRP': 'Personal pronoun',
        'CC': 'Coordinating conjunction'
    }

    result = []
    for word, tag in tagged:
        meaning = tag_meanings.get(tag, tag)
        result.append(f"{word:15} → {tag:5} ({meaning})")
    return "\\n".join(result)

if __name__ == "__main__":
    sentences = [
        "The quick brown fox jumps over the lazy dog",
        "She sells seashells by the seashore",
        "I am running to the store"
    ]

    for sentence in sentences:
        print(f"\\nSentence: {sentence}")
        tagged = pos_tag_text(sentence)
        print(explain_tags(tagged))

    # User input
    user_text = input("\\nEnter a sentence to tag: ")
    tagged = pos_tag_text(user_text)
    print("\\nPOS Tags:")
    print(explain_tags(tagged))
        '''
    },
    "demo": {
        "inputs": {"text": "The quick brown fox jumps"},
        "run": "pos_tag_text(text)"
    }
}
