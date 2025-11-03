CONCEPT = {
    "id": "stemming_porter",
    "title": "Porter Stemmer",
    "summary": "Reducing words to their stem using the Porter stemming algorithm.",
    "tutorial": """
    <h2>Porter Stemmer</h2>
    <p>Stemming reduces words to their root form by removing affixes. The Porter Stemmer (1980) uses a series of rules to strip suffixes. For example: "running" → "run", "flies" → "fli".</p>
    <p>While fast and simple, stemming can be aggressive and produce non-words. It's useful for information retrieval where exact word forms matter less than semantic similarity.</p>
    """,
    "code": {
        "python": """
# Simplified stemming rules (Porter-like)
def simple_stem(word: str) -> str:
    word = word.lower()

    # Rule 1: Remove common suffixes
    suffixes = ['ing', 'ed', 'es', 's', 'ly', 'ment', 'ness']

    for suffix in suffixes:
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            return word[:-len(suffix)]

    return word

if __name__ == "__main__":
    words = ["running", "flies", "easily", "happiness", "coded"]

    print("Stemming examples:")
    for word in words:
        print(f"  {word} → {simple_stem(word)}")
        """
    },
    "demo": {
        "inputs": {"word": "running"},
        "run": "simple_stem(word)"
    }
}
