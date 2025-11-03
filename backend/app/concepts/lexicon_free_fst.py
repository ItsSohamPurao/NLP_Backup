CONCEPT = {
    "id": "lexicon_free_fst",
    "title": "Lexicon-Free FST",
    "summary": "Finite State Transducers for morphological analysis without fixed dictionaries.",
    "tutorial": """
    <h2>Lexicon-Free Finite State Transducers</h2>
    <p>Finite State Transducers (FST) map input sequences to output sequences through state transitions. Lexicon-free FSTs handle morphology using rules rather than exhaustive word lists, making them efficient for agglutinative languages with complex word formation.</p>
    <p>FSTs can model phonological rules, morphological processes (prefixing, suffixing), and orthographic changes. They're compact and fast but require careful rule design.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize
import re

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

class MorphologicalFST:
    """Finite State Transducer for morphological analysis"""

    def __init__(self):
        # Plural formation rules (order matters!)
        self.plural_rules = [
            (r'([^aeiou])y$', r'\\1ies'),  # baby -> babies, city -> cities
            (r'(s|ss|sh|ch|x|z)$', r'\\1es'),  # bus -> buses, box -> boxes, church -> churches
            (r'(fe?)$', r'ves'),  # knife -> knives, life -> lives
            (r'([^aeiou])o$', r'\\1oes'),  # hero -> heroes, potato -> potatoes
            (r'$', 's')  # default: add 's'
        ]

        # Past tense rules
        self.past_tense_rules = [
            (r'e$', 'd'),  # love -> loved, hope -> hoped
            (r'([^aeiou])y$', r'\\1ied'),  # try -> tried, cry -> cried
            (r'([aeiou][^aeiouwxy])$', r'\\1\\1ed'),  # stop -> stopped (simple doubling)
            (r'$', 'ed')  # default: add 'ed'
        ]

        # Verb conjugation (3rd person singular)
        self.third_person_rules = [
            (r'(s|ss|sh|ch|x|z|o)$', r'\\1es'),  # pass -> passes, go -> goes
            (r'([^aeiou])y$', r'\\1ies'),  # try -> tries
            (r'$', 's')  # default: add 's'
        ]

    def pluralize(self, word: str) -> dict:
        """Convert word to plural using FST rules"""
        word_lower = word.lower()
        for pattern, replacement in self.plural_rules:
            if re.search(pattern, word_lower):
                plural = re.sub(pattern, replacement, word_lower)
                return {
                    "input": word,
                    "output": plural,
                    "rule_applied": f"{pattern} -> {replacement}",
                    "operation": "pluralization"
                }
        return {"input": word, "output": word + "s", "rule_applied": "default", "operation": "pluralization"}

    def past_tense(self, verb: str) -> dict:
        """Convert verb to past tense using FST rules"""
        verb_lower = verb.lower()
        for pattern, replacement in self.past_tense_rules:
            if re.search(pattern, verb_lower):
                past = re.sub(pattern, replacement, verb_lower)
                return {
                    "input": verb,
                    "output": past,
                    "rule_applied": f"{pattern} -> {replacement}",
                    "operation": "past_tense"
                }
        return {"input": verb, "output": verb + "ed", "rule_applied": "default", "operation": "past_tense"}

    def third_person(self, verb: str) -> dict:
        """Convert verb to 3rd person singular using FST rules"""
        verb_lower = verb.lower()
        for pattern, replacement in self.third_person_rules:
            if re.search(pattern, verb_lower):
                form = re.sub(pattern, replacement, verb_lower)
                return {
                    "input": verb,
                    "output": form,
                    "rule_applied": f"{pattern} -> {replacement}",
                    "operation": "third_person"
                }
        return {"input": verb, "output": verb + "s", "rule_applied": "default", "operation": "third_person"}

    def analyze_text(self, text: str) -> dict:
        """Analyze text and apply FST transformations"""
        tokens = word_tokenize(text)
        words = [t for t in tokens if t.isalpha()]

        transformations = []
        for word in words[:5]:  # First 5 words
            transformations.append({
                "original": word,
                "plural": self.pluralize(word)["output"],
                "past_tense": self.past_tense(word)["output"],
                "third_person": self.third_person(word)["output"]
            })

        return {
            "text": text,
            "tokens_analyzed": len(words),
            "transformations": transformations
        }

if __name__ == "__main__":
    print("Lexicon-Free FST Demo\\n")
    print("="*60)

    fst = MorphologicalFST()

    # Test pluralization
    print("1. Plural Formation FST:\\n")
    test_words = ["cat", "baby", "bus", "box", "church", "knife", "hero"]

    for word in test_words:
        result = fst.pluralize(word)
        print(f"   {result['input']:12} -> {result['output']:15} (rule: {result['rule_applied']})")

    # Test past tense
    print("\\n2. Past Tense Formation FST:\\n")
    verbs = ["walk", "love", "try", "stop", "cry"]

    for verb in verbs:
        result = fst.past_tense(verb)
        print(f"   {result['input']:12} -> {result['output']:15} (rule: {result['rule_applied']})")

    # Test 3rd person
    print("\\n3. Third Person Singular FST:\\n")
    verbs_3rd = ["run", "pass", "try", "go", "walk"]

    for verb in verbs_3rd:
        result = fst.third_person(verb)
        print(f"   {result['input']:12} -> {result['output']:15} (rule: {result['rule_applied']})")

    # Analyze text
    print("\\n4. Text Analysis:\\n")
    sample_text = "The cat walk in the park"
    text_result = fst.analyze_text(sample_text)

    print(f"Text: {text_result['text']}")
    print(f"\\nTransformations:")
    for t in text_result['transformations']:
        print(f"   {t['original']:10} -> Plural: {t['plural']:10}, Past: {t['past_tense']:10}, 3rd: {t['third_person']}")

    # User input
    print("\\n" + "="*60)
    user_word = input("\\nEnter a word to pluralize using FST: ")
    user_result = fst.pluralize(user_word)
    print(f"\\nInput: {user_result['input']}")
    print(f"Output: {user_result['output']}")
    print(f"Rule: {user_result['rule_applied']}")
        '''
    },
    "demo": {
        "inputs": {"word": "baby"},
        "run": "MorphologicalFST().pluralize(word)"
    }
}
