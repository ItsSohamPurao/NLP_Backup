CONCEPT = {
    "id": "applications_question_answering",
    "title": "Question Answering",
    "summary": "Systems that provide direct answers to natural language questions.",
    "tutorial": """
    <h2>Question Answering</h2>
    <p>Question Answering (QA) systems provide precise answers to user questions. Two main types exist: (1) extractive QA (finding answer spans in documents, e.g., SQuAD) and (2) generative QA (generating answers, e.g., ChatGPT).</p>
    <p>Techniques include reading comprehension models, knowledge base querying, and retrieval-augmented generation. Modern transformers excel at understanding question context and locating relevant information.</p>
    """,
    "code": {
        "python": '''
import nltk
from nltk import word_tokenize, sent_tokenize, pos_tag
from nltk.corpus import stopwords
from collections import Counter

# Ensure NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)
    nltk.download('stopwords', quiet=True)

# Knowledge base
kb = {
    "capital of france": "Paris",
    "largest ocean": "Pacific Ocean",
    "python": "A programming language created by Guido van Rossum",
    "nlp": "Natural Language Processing, a field of AI focused on human language",
    "machine learning": "A subset of AI that enables systems to learn from data"
}

# Context passages for extractive QA
context = """
Natural Language Processing (NLP) is a field of artificial intelligence that focuses on the interaction
between computers and humans through natural language. The ultimate objective of NLP is to read, decipher,
understand, and make sense of human languages in a valuable way. Most NLP techniques rely on machine learning
to derive meaning from human languages. Machine learning is a subset of artificial intelligence that enables
systems to learn and improve from experience without being explicitly programmed. Python is a popular
programming language for NLP due to its rich ecosystem of libraries like NLTK, spaCy, and transformers.
"""

def simple_qa(question: str, knowledge_base: dict = None) -> str:
    """Simple pattern-based QA using keyword matching"""
    if knowledge_base is None:
        knowledge_base = kb

    question = question.lower().strip("?")

    # Simple pattern matching
    for key in knowledge_base:
        if key.lower() in question:
            return knowledge_base[key]

    return "I don't know the answer."

def extractive_qa(question: str, context_text: str = None) -> dict:
    """Extractive QA: find answer span in context using NLTK"""
    if context_text is None:
        context_text = context

    # Tokenize question and context
    question_tokens = word_tokenize(question.lower())
    sentences = sent_tokenize(context_text)

    # Remove stopwords from question
    try:
        stop_words = set(stopwords.words('english'))
    except:
        stop_words = set(['what', 'is', 'the', 'a', 'an', 'in', 'of', 'to', 'for'])

    question_keywords = [w for w in question_tokens if w.isalnum() and w not in stop_words]

    # Score each sentence by keyword overlap
    best_sentence = None
    best_score = 0

    for sent in sentences:
        sent_tokens = [w.lower() for w in word_tokenize(sent)]
        overlap = sum(1 for kw in question_keywords if kw in sent_tokens)

        if overlap > best_score:
            best_score = overlap
            best_sentence = sent

    # Extract answer from best sentence
    if best_sentence:
        # POS tag to find key noun phrases
        sent_tokens = word_tokenize(best_sentence)
        pos_tags = pos_tag(sent_tokens)

        # Extract noun phrases as potential answers
        noun_phrases = []
        current_np = []

        for word, pos in pos_tags:
            if pos.startswith('NN') or pos.startswith('JJ'):
                current_np.append(word)
            else:
                if current_np:
                    noun_phrases.append(' '.join(current_np))
                    current_np = []

        if current_np:
            noun_phrases.append(' '.join(current_np))

        return {
            "question": question,
            "answer_sentence": best_sentence.strip(),
            "confidence_score": best_score,
            "key_phrases": noun_phrases[:3] if noun_phrases else [],
            "method": "extractive (sentence-level)"
        }
    else:
        return {
            "question": question,
            "answer_sentence": "No relevant answer found",
            "confidence_score": 0,
            "key_phrases": [],
            "method": "extractive (sentence-level)"
        }

if __name__ == "__main__":
    print("Question Answering Demo\\n")
    print("="*60)

    # Pattern-based QA
    print("1. Pattern-based QA (Knowledge Base):\\n")
    questions = [
        "What is the capital of France?",
        "Tell me about Python",
        "What is machine learning?"
    ]

    for q in questions:
        answer = simple_qa(q, kb)
        print(f"Q: {q}")
        print(f"A: {answer}\\n")

    # Extractive QA
    print("\\n2. Extractive QA (Context-based):\\n")
    extractive_questions = [
        "What is NLP?",
        "What is machine learning?",
        "What programming language is popular for NLP?"
    ]

    for q in extractive_questions:
        result = extractive_qa(q, context)
        print(f"Q: {q}")
        print(f"A: {result['answer_sentence']}")
        print(f"   Confidence: {result['confidence_score']}")
        if result['key_phrases']:
            print(f"   Key phrases: {', '.join(result['key_phrases'])}\\n")

    # User input
    print("="*60)
    user_question = input("\\nAsk a question about NLP or machine learning: ")
    user_result = extractive_qa(user_question, context)
    print(f"\\nAnswer: {user_result['answer_sentence']}")
    print(f"Confidence: {user_result['confidence_score']}")
        '''
    },
    "demo": {
        "inputs": {"question": "What is NLP?"},
        "run": "extractive_qa(question, context)"
    }
}
