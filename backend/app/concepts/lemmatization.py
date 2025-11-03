CONCEPT = {
    "id": "lemmatization",
    "title": "Lemmatization",
    "summary": "Converting words to their dictionary form (lemma) using vocabulary and morphology.",
    "tutorial": """
    <h2>Lemmatization</h2>
    <p>Lemmatization reduces words to their base dictionary form (lemma) while ensuring the result is a valid word. Unlike stemming, it uses vocabulary and morphological analysis: "running" → "run", "better" → "good".</p>
    <p>Lemmatization requires POS tags for accuracy (e.g., "meeting" as noun vs verb). It's more accurate than stemming but slower. Tools like NLTK's WordNetLemmatizer and spaCy provide this functionality.</p>
    """,
    "code": {
        "python": """
# Simple lemmatization using dictionary lookup
def simple_lemmatize(word: str, pos: str = 'v') -> str:
    # Simplified lemma dictionary
    lemma_dict = {
        'running': 'run',
        'ran': 'run',
        'better': 'good',
        'was': 'be',
        'were': 'be',
        'is': 'be',
        'flies': 'fly',
        'geese': 'goose'
    }

    word_lower = word.lower()
    return lemma_dict.get(word_lower, word_lower)

if __name__ == "__main__":
    words = ["running", "ran", "better", "flies", "geese", "is"]

    print("Lemmatization examples:")
    for word in words:
        print(f"  {word} → {simple_lemmatize(word)}")
        """
    },
    "demo": {
        "inputs": {"word": "running"},
        "run": "simple_lemmatize(word)"
    }
}
