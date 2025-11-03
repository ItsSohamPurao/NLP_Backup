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
# Simple extractive summarization (first N sentences)
def extractive_summary(text: str, num_sentences: int = 2) -> str:
    import re
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    # Return first N sentences
    summary_sentences = sentences[:num_sentences]
    return ". ".join(summary_sentences) + "."

if __name__ == "__main__":
    document = """Natural language processing is fascinating.
    It enables computers to understand human language.
    Applications include translation and chatbots.
    The field continues to grow rapidly."""

    print("Original:", document)
    print("\\nSummary:", extractive_summary(document, 2))
'''
    },
    "demo": {
        "inputs": {"text": "Natural language processing is fascinating. It enables computers to understand human language. Applications include translation and chatbots."},
        "run": "extractive_summary(text, 2)"
    }
}
