from backend.app.concepts.tokenization import CONCEPT

def test_regex_tokenize_example_executes():
    ns = {}
    code = CONCEPT["code"]["python"]
    exec(code, ns, ns)  # should not raise
