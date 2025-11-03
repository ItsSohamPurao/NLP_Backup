CONCEPT = {
    "id": "applications_text_summarization",
    "title": "Text Summarization",
    "summary": "Generating concise summaries of longer documents automatically.",
    "tutorial": """
    <h2>Text Summarization</h2>
    <p>Text Summarization condenses documents while preserving key information. Two main approaches: (1) <strong>Extractive</strong>—selecting important sentences from the original text, and (2) <strong>Abstractive</strong>—generating new sentences that capture the essence.</p>
    <p>Extractive methods use scoring (TF-IDF, TextRank) to rank sentences. Abstractive methods employ sequence-to-sequence models (transformers) to generate summaries. Applications include news aggregation and document management.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from collections import Counter
import math

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('stopwords', quiet=True)

def extractive_summary(text: str, num_sentences: int = 2) -> str:
    """Simple extractive summarization (first N sentences)"""
    sentences = sent_tokenize(text)
    sentences = [s.strip() for s in sentences if s.strip()]

    # Return first N sentences
    summary_sentences = sentences[:num_sentences]
    return " ".join(summary_sentences)

def tfidf_extractive_summary(text: str, num_sentences: int = 2) -> dict:
    """Extractive summarization using TF-IDF sentence scoring"""
    # Tokenize into sentences
    sentences = sent_tokenize(text)
    if len(sentences) <= num_sentences:
        return {
            "original_sentences": len(sentences),
            "summary_sentences": sentences,
            "summary": " ".join(sentences)
        }

    # Get stopwords
    try:
        stop_words = set(stopwords.words('english'))
    except:
        stop_words = set(['the', 'a', 'an', 'in', 'of', 'to', 'for', 'is', 'was', 'are', 'and'])

    # Tokenize sentences and calculate word frequencies
    word_freq = Counter()
    sentence_tokens = []

    for sent in sentences:
        tokens = [w.lower() for w in word_tokenize(sent) if w.isalpha() and w.lower() not in stop_words]
        sentence_tokens.append(tokens)
        word_freq.update(tokens)

    # Calculate TF scores for words
    max_freq = max(word_freq.values()) if word_freq else 1
    word_tf = {word: freq / max_freq for word, freq in word_freq.items()}

    # Calculate IDF scores (simplified)
    num_docs = len(sentences)
    word_doc_count = Counter()
    for tokens in sentence_tokens:
        word_doc_count.update(set(tokens))

    word_idf = {word: math.log(num_docs / (count + 1)) for word, count in word_doc_count.items()}

    # Calculate TF-IDF for each word
    word_tfidf = {word: word_tf[word] * word_idf.get(word, 0) for word in word_tf}

    # Score sentences based on TF-IDF
    sentence_scores = []
    for i, tokens in enumerate(sentence_tokens):
        if tokens:
            score = sum(word_tfidf.get(w, 0) for w in tokens) / len(tokens)
            sentence_scores.append((i, score, sentences[i]))

    # Sort by score and select top N
    sentence_scores.sort(key=lambda x: x[1], reverse=True)
    top_sentences = sentence_scores[:num_sentences]

    # Sort by original order
    top_sentences.sort(key=lambda x: x[0])

    summary_sents = [s[2] for s in top_sentences]

    return {
        "original_sentences": len(sentences),
        "selected_sentences": num_sentences,
        "summary_sentences": summary_sents,
        "summary": " ".join(summary_sents),
        "sentence_scores": [(i, round(score, 4)) for i, score, _ in sentence_scores[:5]]
    }

if __name__ == "__main__":
    print("Text Summarization Demo\\n")
    print("="*60)

    document = """
    Natural language processing is a fascinating field of artificial intelligence. It enables computers
    to understand and process human language in meaningful ways. Applications of NLP include machine
    translation, sentiment analysis, and chatbots. Machine learning algorithms power most modern NLP systems.
    Deep learning has revolutionized the field with transformer models. These models can generate human-like
    text and understand context better than ever before. The field continues to grow rapidly with new
    breakthroughs every year. Companies invest heavily in NLP research and development.
    """

    print("Original text:")
    print(document.strip())
    print(f"\\nOriginal length: {len(sent_tokenize(document))} sentences\\n")

    # Simple extractive summary
    print("1. Simple Extractive Summary (first 3 sentences):")
    simple_summary = extractive_summary(document, 3)
    print(simple_summary)

    # TF-IDF based summary
    print("\\n2. TF-IDF Based Extractive Summary (top 3 sentences):")
    tfidf_result = tfidf_extractive_summary(document, 3)
    print(tfidf_result['summary'])
    print(f"\\nTop sentence scores: {tfidf_result['sentence_scores']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("\\nEnter text to summarize (or press Enter for default): ")
    if user_text.strip():
        num_sents = int(input("Number of sentences in summary (default 2): ") or "2")
        user_result = tfidf_extractive_summary(user_text, num_sents)
        print(f"\\nSummary ({user_result['selected_sentences']} of {user_result['original_sentences']} sentences):")
        print(user_result['summary'])
'''
    },
    "demo": {
        "inputs": {"text": "Natural language processing is fascinating. It enables computers to understand human language. Applications include translation and chatbots. The field continues to grow rapidly."},
        "run": "tfidf_extractive_summary(text, 2)"
    }
}
