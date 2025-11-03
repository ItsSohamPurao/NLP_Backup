CONCEPT = {
    "id": "applications_machine_translation",
    "title": "Machine Translation",
    "summary": "Automatic translation between languages using statistical and neural methods.",
    "tutorial": """
    <h2>Machine Translation</h2>
    <p>Machine Translation (MT) automatically converts text from one language to another. Early approaches used rule-based systems, followed by statistical MT (phrase-based models using parallel corpora), and modern neural MT (sequence-to-sequence models with attention mechanisms).</p>
    <p>Challenges include handling idioms, maintaining context, preserving grammatical structure, and dealing with low-resource languages. Transformer-based models like Google Translate now achieve near-human quality for many language pairs.</p>
    """,
    "code": {
        "python": """
# Simple word-by-word translation (toy example)
def simple_translate(text: str, dictionary: dict) -> str:
    words = text.lower().split()
    translated = [dictionary.get(w, w) for w in words]
    return " ".join(translated)

if __name__ == "__main__":
    eng_to_spa = {"hello": "hola", "world": "mundo", "cat": "gato"}
    text = "hello world"
    print(f"English: {text}")
    print(f"Spanish: {simple_translate(text, eng_to_spa)}")
        """
    },
    "demo": {
        "inputs": {"text": "hello world"},
        "run": "simple_translate(text, eng_to_spa)"
    }
}
