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
        "python": '''
import nltk
from nltk import word_tokenize, pos_tag

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)

# Simple bilingual dictionary
ENG_TO_SPA = {
    "hello": "hola", "world": "mundo", "cat": "gato", "dog": "perro",
    "house": "casa", "car": "coche", "book": "libro", "water": "agua",
    "food": "comida", "friend": "amigo", "good": "bueno", "bad": "malo",
    "big": "grande", "small": "pequeño", "the": "el", "a": "un",
    "is": "es", "are": "son", "i": "yo", "you": "tú", "my": "mi"
}

def word_by_word_translate(text: str, src_to_tgt: dict = None):
    """Simple word-by-word translation"""
    if src_to_tgt is None:
        src_to_tgt = ENG_TO_SPA

    tokens = word_tokenize(text.lower())
    translated = []
    untranslated = []

    for word in tokens:
        if word in src_to_tgt:
            translated.append(src_to_tgt[word])
        else:
            translated.append(f"[{word}]")
            if word.isalpha():
                untranslated.append(word)

    return {
        "source": text,
        "translation": " ".join(translated),
        "untranslated_words": untranslated
    }

def pos_aware_translate(text: str):
    """POS-aware translation with reordering hints"""
    tokens = word_tokenize(text)
    pos_tags = pos_tag(tokens)

    translation_info = []
    for word, pos in pos_tags:
        word_lower = word.lower()
        if word_lower in ENG_TO_SPA:
            translation_info.append({
                "source": word,
                "pos": pos,
                "translation": ENG_TO_SPA[word_lower]
            })
        else:
            translation_info.append({
                "source": word,
                "pos": pos,
                "translation": f"[{word}]"
            })

    return {
        "source": text,
        "translation_details": translation_info,
        "simple_translation": " ".join([t["translation"] for t in translation_info])
    }

if __name__ == "__main__":
    print("Machine Translation Demo (English to Spanish)\\n")
    print("="*60)

    # Simple translations
    examples = [
        "hello world",
        "the cat is big",
        "my friend has a dog",
        "good food and water"
    ]

    for text in examples:
        result = word_by_word_translate(text)
        print(f"English: {result['source']}")
        print(f"Spanish: {result['translation']}")
        if result['untranslated_words']:
            print(f"Untranslated: {result['untranslated_words']}")
        print()

    # POS-aware translation
    print("="*60)
    print("\\nPOS-Aware Translation:")
    text = "the big cat is my friend"
    pos_result = pos_aware_translate(text)
    print(f"Source: {pos_result['source']}")
    print(f"Translation: {pos_result['simple_translation']}")
    print("\\nWord-by-word details:")
    for detail in pos_result['translation_details']:
        print(f"  {detail['source']} ({detail['pos']}) -> {detail['translation']}")

    # User input
    print("\\n" + "="*60)
    user_text = input("Enter English text to translate to Spanish: ")
    user_result = word_by_word_translate(user_text)
    print(f"\\nTranslation: {user_result['translation']}")
    if user_result['untranslated_words']:
        print(f"Untranslated words: {', '.join(user_result['untranslated_words'])}")
        '''
    },
    "demo": {
        "inputs": {"text": "hello world the cat is good"},
        "run": "word_by_word_translate(text)"
    }
}
