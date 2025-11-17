from __future__ import annotations
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import importlib
import pkgutil
import os

from .graph_builder import GraphBuilder

app = FastAPI(title="NLP Learner API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Load concepts dynamically ---
CONCEPTS_PKG = "app.concepts"

_concepts: List[Dict] = []
for _, module_name, _ in pkgutil.iter_modules([os.path.join(os.path.dirname(__file__), "concepts")]):
    if module_name.startswith("__"): continue
    mod = importlib.import_module(f"{CONCEPTS_PKG}.{module_name}")
    if hasattr(mod, "CONCEPT"):
        _concepts.append(mod.CONCEPT)

_concepts = sorted(_concepts, key=lambda c: c["title"])  # stable order
_graph_cache: Dict[str, Dict] = {}
_graph_3d_cache: Dict[str, Dict] = {}

class SearchReq(BaseModel):
    q: str

class DemoReq(BaseModel):
    inputs: Dict[str, str]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/concepts")
def list_concepts():
    return [{"id": c["id"], "title": c["title"], "summary": c.get("summary", "")} for c in _concepts]

@app.get("/concepts/{cid}")
def get_concept(cid: str):
    for c in _concepts:
        if c["id"] == cid:
            return c
    raise HTTPException(404, "concept not found")

@app.get("/graph")
def get_graph(metric: str = "euclidean", k: int = None):
    """Get 2D graph with adaptive or fixed k-NN"""
    metric = metric.lower()
    if metric not in {"euclidean", "manhattan", "hamming", "cosine"}:
        raise HTTPException(400, "invalid metric")
    cache_key = f"{metric}_{k if k else 'adaptive'}"
    if cache_key not in _graph_cache:
        gb = GraphBuilder(_concepts)
        _graph_cache[cache_key] = gb.build(metric=metric, k=k)
    return _graph_cache[cache_key]

@app.get("/graph3d")
def get_graph_3d(metric: str = "euclidean", k: int = None):
    """Get 3D graph with UMAP coordinates and adaptive or fixed k-NN"""
    metric = metric.lower()
    if metric not in {"euclidean", "manhattan", "hamming", "cosine"}:
        raise HTTPException(400, "invalid metric")
    cache_key = f"{metric}_{k if k else 'adaptive'}"
    if cache_key not in _graph_3d_cache:
        gb = GraphBuilder(_concepts)
        _graph_3d_cache[cache_key] = gb.build_3d(metric=metric, k=k)
    return _graph_3d_cache[cache_key]

@app.post("/search")
def search(req: SearchReq):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    docs = [c["tutorial"] or c["summary"] for c in _concepts]
    vec = TfidfVectorizer(ngram_range=(1,2)).fit(docs + [req.q])
    X = vec.transform(docs)
    qv = vec.transform([req.q])
    sims = cosine_similarity(X, qv).ravel()
    order = sims.argsort()[::-1]
    return [{"id": _concepts[i]["id"], "title": _concepts[i]["title"], "score": float(sims[i])} for i in order[:10]]

@app.post("/demo/{cid}")
def execute_demo(cid: str, req: DemoReq):
    """Execute a concept's demo with user inputs"""
    # Find the concept
    concept = None
    for c in _concepts:
        if c["id"] == cid:
            concept = c
            break

    if not concept:
        raise HTTPException(404, "concept not found")

    if "demo" not in concept or "code" not in concept:
        raise HTTPException(400, "concept has no executable demo")

    try:
        # Execute the concept's code with user inputs
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr

        # Create a safe namespace with NLTK and common imports
        namespace = {
            '__builtins__': __builtins__,
            'nltk': __import__('nltk'),
            'word_tokenize': __import__('nltk').word_tokenize,
            'pos_tag': __import__('nltk').pos_tag,
            'ne_chunk': __import__('nltk').ne_chunk,
            'Counter': __import__('collections').Counter,
            're': __import__('re'),
        }

        # Add user inputs to namespace
        namespace.update(req.inputs)

        # Execute the concept's Python code
        code = concept["code"].get("python", "")

        # Capture output
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()

        with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
            exec(code, namespace)

            # Execute the demo run instruction if provided
            if "run" in concept["demo"]:
                run_expr = concept["demo"]["run"]
                result = eval(run_expr, namespace)
            else:
                result = None

        return {
            "success": True,
            "result": str(result) if result is not None else stdout_capture.getvalue(),
            "output": stdout_capture.getvalue(),
            "error": stderr_capture.getvalue() if stderr_capture.getvalue() else None
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "result": None,
            "output": None
        }


