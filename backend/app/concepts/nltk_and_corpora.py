CONCEPT = {
    "id": "nltk_and_corpora",
    "title": "NLTK and Corpora",
    "summary": "Using NLTK to access and work with linguistic corpora.",
    "tutorial": """
    <h2>NLTK and Corpora</h2>
    <p>NLTK provides access to over 50 corpora and lexical resources including the Brown Corpus, Penn Treebank, WordNet, and more. Corpora are large collections of text used for linguistic research and training NLP models.</p>
    <p>Common NLTK corpora: <code>brown</code> (tagged American English), <code>gutenberg</code> (literary texts), <code>reuters</code> (news articles), and <code>movie_reviews</code> (sentiment analysis). Access via <code>nltk.corpus</code> module.</p>
    """,
    "code": {
        "python": """
# Simulating corpus access without NLTK dependency
class SimpleCorpus:
    def __init__(self, name: str):
        self.name = name
        # Sample mini-corpora
        self.data = {
            "brown": ["The cat sat on the mat", "A dog ran in the park"],
            "reuters": ["Market prices rose today", "Stock exchange closed"],
            "gutenberg": ["It was the best of times", "Call me Ishmael"]
        }

    def sents(self) -> list:
        return self.data.get(self.name, [])

    def words(self) -> list:
        all_words = []
        for sent in self.sents():
            all_words.extend(sent.split())
        return all_words

if __name__ == "__main__":
    corpus = SimpleCorpus("brown")
    print(f"Corpus: {corpus.name}")
    print(f"Sentences: {corpus.sents()}")
    print(f"Word count: {len(corpus.words())}")
        """
    },
    "demo": {
        "inputs": {"corpus_name": "brown"},
        "run": "SimpleCorpus(corpus_name).words()"
    }
}
