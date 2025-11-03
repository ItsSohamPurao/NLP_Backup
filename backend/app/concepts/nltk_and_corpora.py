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
        "python": '''
import nltk
from nltk.corpus import brown, gutenberg, reuters

# Ensure NLTK corpora data
try:
    nltk.data.find('corpora/brown')
except LookupError:
    nltk.download('brown', quiet=True)

try:
    nltk.data.find('corpora/gutenberg')
except LookupError:
    nltk.download('gutenberg', quiet=True)

def explore_brown_corpus():
    """Explore the Brown Corpus"""
    categories = brown.categories()
    sample_sents = brown.sents(categories=[categories[0]])[:3]

    return {
        'name': 'Brown Corpus',
        'categories': categories[:5],
        'total_words': len(brown.words()),
        'sample_sentences': [' '.join(sent) for sent in sample_sents]
    }

def explore_gutenberg_corpus():
    """Explore Project Gutenberg corpus"""
    fileids = gutenberg.fileids()
    sample_text = gutenberg.words(fileids[0])[:50]

    return {
        'name': 'Gutenberg Corpus',
        'books': fileids[:5],
        'total_words': len(gutenberg.words()),
        'sample_words': list(sample_text)
    }

def get_corpus_stats(corpus_name: str):
    """Get statistics for a specific corpus"""
    if corpus_name.lower() == 'brown':
        return explore_brown_corpus()
    elif corpus_name.lower() == 'gutenberg':
        return explore_gutenberg_corpus()
    else:
        return {'error': 'Corpus not found. Try: brown, gutenberg'}

if __name__ == "__main__":
    print("NLTK Corpora Explorer\\n")

    # Brown Corpus
    print("="*60)
    brown_stats = explore_brown_corpus()
    print(f"Corpus: {brown_stats['name']}")
    print(f"Categories: {brown_stats['categories']}")
    print(f"Total words: {brown_stats['total_words']:,}")
    print(f"Sample sentences:")
    for sent in brown_stats['sample_sentences']:
        print(f"  - {sent[:80]}...")

    # Gutenberg Corpus
    print("\\n" + "="*60)
    gut_stats = explore_gutenberg_corpus()
    print(f"Corpus: {gut_stats['name']}")
    print(f"Books: {gut_stats['books']}")
    print(f"Total words: {gut_stats['total_words']:,}")
    print(f"Sample words: {gut_stats['sample_words'][:20]}")

    # User input
    print("\\n" + "="*60)
    user_corpus = input("Enter corpus name (brown/gutenberg): ")
    user_stats = get_corpus_stats(user_corpus)

    print(f"\\nCorpus Statistics:")
    for key, value in user_stats.items():
        print(f"  {key}: {value}")
        '''
    },
    "demo": {
        "inputs": {"corpus_name": "brown"},
        "run": "get_corpus_stats(corpus_name)"
    }
}
