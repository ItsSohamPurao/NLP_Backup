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
        "python": """
# Timeline representation
nlp_timeline = {
    1950: "Rule-based systems, Georgetown experiment",
    1990: "Statistical NLP, corpus-based methods",
    2000: "Machine learning approaches",
    2013: "Word embeddings (Word2Vec)",
    2017: "Transformer architecture",
    2018: "BERT, GPT models",
    2020: "Large language models (GPT-3, etc.)"
}

if __name__ == "__main__":
    for year, milestone in nlp_timeline.items():
        print(f"{year}: {milestone}")
        """
    },
    "demo": {
        "inputs": {"year": "2017"},
        "run": "nlp_timeline.get(year)"
    }
}
