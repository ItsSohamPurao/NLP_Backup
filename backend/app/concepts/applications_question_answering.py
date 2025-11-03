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
        "python": """
# Simple pattern-based QA system
def simple_qa(question: str, knowledge_base: dict) -> str:
    question = question.lower().strip("?")

    # Simple pattern matching
    for key in knowledge_base:
        if key.lower() in question:
            return knowledge_base[key]

    return "I don't know the answer."

if __name__ == "__main__":
    kb = {
        "capital of france": "Paris",
        "largest ocean": "Pacific Ocean",
        "python": "A programming language"
    }

    q1 = "What is the capital of France?"
    q2 = "Tell me about Python"

    print(f"Q: {q1}")
    print(f"A: {simple_qa(q1, kb)}")
    print(f"\nQ: {q2}")
    print(f"A: {simple_qa(q2, kb)}")
        """
    },
    "demo": {
        "inputs": {"question": "What is the capital of France?"},
        "run": "simple_qa(question, kb)"
    }
}
