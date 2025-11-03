CONCEPT = {
    "id": "computational_tools_text_analysis",
    "title": "Computational Tools for Text Analysis",
    "summary": "Overview of NLP libraries and tools: NLTK, spaCy, Stanford CoreNLP.",
    "tutorial": """
    <h2>Computational Tools for Text Analysis</h2>
    <p>Modern NLP relies on powerful libraries: <strong>NLTK</strong> (Natural Language Toolkit) provides comprehensive resources for teaching and research; <strong>spaCy</strong> offers production-ready, fast processing; <strong>Stanford CoreNLP</strong> provides robust linguistic analysis; <strong>Transformers (Hugging Face)</strong> enables state-of-the-art models.</p>
    <p>These tools provide tokenization, POS tagging, parsing, NER, and more, abstracting complex algorithms into simple APIs.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag, ne_chunk, FreqDist
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import stopwords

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
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)

class NLTKTextAnalyzer:
    """Comprehensive text analysis using NLTK tools"""

    def __init__(self):
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()
        try:
            self.stop_words = set(stopwords.words('english'))
        except:
            self.stop_words = set(['the', 'a', 'an', 'in', 'of', 'to', 'for'])

    def analyze(self, text: str) -> dict:
        """Complete analysis of text using various NLTK tools"""

        # Tokenization
        tokens = word_tokenize(text)
        words = [t.lower() for t in tokens if t.isalpha()]

        # Frequency distribution
        freq_dist = FreqDist(words)

        # POS tagging
        pos_tags = pos_tag(tokens)

        # Stopword removal
        filtered_words = [w for w in words if w not in self.stop_words]

        # Stemming and lemmatization
        stemmed = [self.stemmer.stem(w) for w in filtered_words[:10]]
        lemmatized = [self.lemmatizer.lemmatize(w) for w in filtered_words[:10]]

        # Named Entity Recognition
        ne_tree = ne_chunk(pos_tags)
        entities = []
        for subtree in ne_tree:
            if hasattr(subtree, 'label'):
                entity = " ".join(word for word, tag in subtree.leaves())
                entities.append({"entity": entity, "type": subtree.label()})

        return {
            "text": text[:100] + "..." if len(text) > 100 else text,
            "total_tokens": len(tokens),
            "total_words": len(words),
            "unique_words": len(set(words)),
            "most_common": dict(freq_dist.most_common(5)),
            "pos_distribution": {tag: sum(1 for _, t in pos_tags if t == tag) for _, tag in pos_tags[:20]},
            "stopwords_removed": len(filtered_words),
            "stemmed_sample": stemmed,
            "lemmatized_sample": lemmatized,
            "named_entities": entities,
            "type_token_ratio": round(len(set(words)) / len(words), 4) if words else 0
        }

    def tokenize(self, text: str) -> list:
        """Tokenize text using NLTK"""
        return word_tokenize(text)

    def word_count(self, text: str) -> int:
        """Count words in text"""
        return len([t for t in word_tokenize(text) if t.isalpha()])

    def unique_words(self, text: str) -> int:
        """Count unique words"""
        tokens = [t.lower() for t in word_tokenize(text) if t.isalpha()]
        return len(set(tokens))

if __name__ == "__main__":
    print("NLTK Computational Tools Demo\\n")
    print("="*60)

    analyzer = NLTKTextAnalyzer()

    sample_text = """
    Natural Language Processing is revolutionizing how computers understand human language.
    Companies like Google and Microsoft invest heavily in NLP research. Machine learning
    algorithms enable advanced text analysis and language understanding.
    """

    print(f"Sample text: {sample_text.strip()[:100]}...\\n")

    # Full analysis
    result = analyzer.analyze(sample_text)

    print("NLTK Analysis Results:\\n")
    print(f"1. Tokenization:")
    print(f"   Total tokens: {result['total_tokens']}")
    print(f"   Total words: {result['total_words']}")
    print(f"   Unique words: {result['unique_words']}")

    print(f"\\n2. Frequency Analysis:")
    print(f"   Most common words: {result['most_common']}")
    print(f"   Type-token ratio: {result['type_token_ratio']}")

    print(f"\\n3. Morphological Analysis:")
    print(f"   Stemmed sample: {result['stemmed_sample']}")
    print(f"   Lemmatized sample: {result['lemmatized_sample']}")

    print(f"\\n4. Named Entities:")
    for entity in result['named_entities']:
        print(f"   {entity['entity']} ({entity['type']})")

    print(f"\\n5. POS Distribution (sample):")
    for pos, count in list(result['pos_distribution'].items())[:5]:
        print(f"   {pos}: {count}")

    # User input
    print("\\n" + "="*60)
    user_text = input("\\nEnter text to analyze with NLTK tools: ")
    user_result = analyzer.analyze(user_text)
    print(f"\\nTokens: {user_result['total_tokens']}")
    print(f"Unique words: {user_result['unique_words']}")
    print(f"Most common: {user_result['most_common']}")
        '''
    },
    "demo": {
        "inputs": {"text": "NLP tools make text analysis simple and fast"},
        "run": "NLTKTextAnalyzer().analyze(text)"
    }
}
