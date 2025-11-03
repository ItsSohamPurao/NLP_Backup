CONCEPT = {
    "id": "origin_history_nlp",
    "title": "Origin and History of NLP",
    "summary": "Evolution of NLP from rule-based systems to modern deep learning approaches.",
    "tutorial": """
    <h2>Origin and History of NLP</h2>
    <p>NLP originated in the 1950s with the Georgetown-IBM experiment (1954) demonstrating automatic Russian-to-English translation. Early systems were rule-based, relying on hand-crafted grammars and dictionaries.</p>
    <p>The field evolved through statistical methods in the 1990s (using corpora and probabilistic models), then shifted to machine learning in the 2000s. The current era (2010s-present) is dominated by deep learning with transformers like BERT and GPT achieving state-of-the-art results.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag, FreqDist
from collections import Counter

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)

# Timeline representation
nlp_timeline = {
    1950: "Rule-based systems, Georgetown-IBM experiment (automatic translation)",
    1960: "ELIZA chatbot, pattern matching",
    1970: "Conceptual dependency theory, story understanding",
    1980: "Expert systems, syntactic parsing",
    1990: "Statistical NLP, corpus-based methods, Hidden Markov Models",
    2000: "Machine learning approaches, Support Vector Machines",
    2010: "Deep learning begins, word embeddings research",
    2013: "Word2Vec revolutionizes embeddings",
    2017: "Transformer architecture introduced (Attention is All You Need)",
    2018: "BERT, GPT models achieve state-of-the-art",
    2020: "Large language models (GPT-3, T5)",
    2022: "ChatGPT and conversational AI breakthrough"
}

def analyze_nlp_era(text: str) -> dict:
    """Analyze text using techniques from different NLP eras"""
    # 1950s-1980s: Rule-based approach (simple pattern matching)
    rule_based = {
        "contains_nlp": "nlp" in text.lower(),
        "contains_learning": "learning" in text.lower() or "machine learning" in text.lower(),
        "word_count": len(text.split())
    }

    # 1990s-2000s: Statistical approach (frequency analysis)
    tokens = word_tokenize(text.lower())
    tokens = [t for t in tokens if t.isalpha()]
    freq_dist = FreqDist(tokens)
    statistical = {
        "total_tokens": len(tokens),
        "unique_tokens": len(freq_dist),
        "most_common": dict(freq_dist.most_common(5)),
        "type_token_ratio": round(len(freq_dist) / len(tokens), 4) if tokens else 0
    }

    # 2000s-2010s: Machine learning features (POS tagging)
    pos_tags = pos_tag(word_tokenize(text))
    pos_counts = Counter(tag for word, tag in pos_tags)
    ml_features = {
        "pos_distribution": dict(pos_counts.most_common(5)),
        "noun_count": sum(count for tag, count in pos_counts.items() if tag.startswith('NN')),
        "verb_count": sum(count for tag, count in pos_counts.items() if tag.startswith('VB'))
    }

    return {
        "text": text[:100] + "..." if len(text) > 100 else text,
        "rule_based_analysis": rule_based,
        "statistical_analysis": statistical,
        "ml_features": ml_features
    }

def get_timeline() -> dict:
    """Get NLP timeline"""
    return nlp_timeline

def get_milestone(year: int) -> str:
    """Get milestone for a specific year"""
    return nlp_timeline.get(year, "No major milestone recorded for this year")

if __name__ == "__main__":
    print("NLP Timeline - Key Milestones\\n")
    print("="*60)
    for year, milestone in sorted(nlp_timeline.items()):
        print(f"{year}: {milestone}")

    print("\\n" + "="*60)
    print("\\nEvolution of NLP Techniques Demo\\n")

    sample_text = """
    Natural language processing has evolved dramatically from rule-based systems to modern
    deep learning approaches. Machine learning revolutionized the field in the 2000s.
    """

    result = analyze_nlp_era(sample_text)
    print(f"Text: {result['text']}\\n")
    print("1950s-1980s Rule-Based Analysis:")
    print(f"   {result['rule_based_analysis']}\\n")
    print("1990s-2000s Statistical Analysis:")
    print(f"   {result['statistical_analysis']}\\n")
    print("2000s-2010s ML Feature Analysis:")
    print(f"   {result['ml_features']}\\n")

    # User input
    print("="*60)
    user_text = input("\\nEnter text to analyze with different NLP era techniques: ")
    user_result = analyze_nlp_era(user_text)
    print(f"\\nRule-based: {user_result['rule_based_analysis']}")
    print(f"Statistical: {user_result['statistical_analysis']}")
    print(f"ML features: {user_result['ml_features']}")
        '''
    },
    "demo": {
        "inputs": {"text": "Natural language processing evolved from rule-based systems to machine learning"},
        "run": "analyze_nlp_era(text)"
    }
}
