CONCEPT = {
    "id": "stages_in_nlp",
    "title": "Stages in NLP Pipeline",
    "summary": "Sequential processing stages from raw text to semantic understanding.",
    "tutorial": """
    <h2>Stages in NLP Pipeline</h2>
    <p>NLP processing typically follows a multi-stage pipeline: (1) Text acquisition and preprocessing, (2) Tokenization and normalization, (3) Morphological analysis (stemming/lemmatization), (4) Part-of-speech tagging, (5) Syntactic parsing, (6) Semantic analysis, and (7) Pragmatic/discourse analysis.</p>
    <p>Each stage builds on the previous, transforming raw text into structured representations that capture linguistic information at different levels.</p>
    """,
    "code": {
        "python": """
# Simple NLP pipeline stages
def nlp_pipeline(text: str) -> dict:
    # Stage 1: Tokenization
    tokens = text.lower().split()

    # Stage 2: Normalization (remove punctuation)
    import re
    normalized = [re.sub(r'[^\w]', '', t) for t in tokens if t]

    # Stage 3: Basic analysis
    result = {
        "original": text,
        "tokens": tokens,
        "normalized": [t for t in normalized if t],
        "token_count": len([t for t in normalized if t])
    }
    return result

if __name__ == "__main__":
    text = "Hello, world! This is NLP."
    print(nlp_pipeline(text))
        """
    },
    "demo": {
        "inputs": {"text": "Hello, world! This is NLP."},
        "run": "nlp_pipeline(text)"
    }
}
