CONCEPT = {
    "id": "ambiguities_english_indian",
    "title": "Ambiguities in English and Indian Languages",
    "summary": "Types of linguistic ambiguity: lexical, syntactic, and semantic.",
    "tutorial": """
    <h2>Ambiguities in Language</h2>
    <p>Ambiguity is a core challenge in NLP. <strong>Lexical ambiguity</strong> occurs when a word has multiple meanings (bank = financial institution or river edge). <strong>Syntactic ambiguity</strong> arises from multiple parse trees ("I saw the man with the telescope"). <strong>Semantic ambiguity</strong> involves meaning interpretation.</p>
    <p>Indian languages add complexity with code-mixing (Hindi-English), rich morphology, and free word order. Context and world knowledge are essential for disambiguation.</p>
    """,
    "code": {
        "python": """
# Demonstrating lexical ambiguity
def identify_ambiguity(word: str) -> list:
    lexicon = {
        "bank": ["financial institution", "river edge"],
        "bat": ["flying mammal", "sports equipment"],
        "light": ["illumination", "not heavy"]
    }
    return lexicon.get(word.lower(), ["No ambiguity found"])

if __name__ == "__main__":
    print("'bank':", identify_ambiguity("bank"))
    print("'bat':", identify_ambiguity("bat"))
        """
    },
    "demo": {
        "inputs": {"word": "bank"},
        "run": "identify_ambiguity(word)"
    }
}
