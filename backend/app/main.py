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

class SearchReq(BaseModel):
    q: str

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
def get_graph(metric: str = "euclidean"):
    metric = metric.lower()
    if metric not in {"euclidean", "manhattan", "hamming"}:
        raise HTTPException(400, "invalid metric")
    if metric not in _graph_cache:
        gb = GraphBuilder(_concepts)
        _graph_cache[metric] = gb.build(metric=metric)
    return _graph_cache[metric]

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
