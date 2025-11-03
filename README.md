# NLP Learner

Interactive concept graph for NLP topics with per-concept tutorials and code.

## Overview

NLP Learner is an educational web application that visualizes Natural Language Processing concepts as an interactive knowledge graph. Each node represents an NLP concept with tutorials, runnable code examples, and demonstrations. The graph uses three different distance metrics (Euclidean, Manhattan, Hamming) to show semantic relationships between concepts based on TF-IDF embeddings.

## Features

- **Interactive Concept Graph**: Visualize 40+ NLP concepts and their relationships
- **Multiple Distance Metrics**: Switch between Euclidean, Manhattan, and Hamming distance
- **Rich Content**: Each concept includes:
  - Educational tutorial
  - Runnable Python code examples
  - Interactive demonstrations
- **Search Functionality**: Find concepts by text similarity
- **Fast & Local**: Uses TF-IDF for embeddings (no large model downloads)
- **Extensible**: Easy to add new concepts or swap in transformer-based embeddings

## Architecture

### Backend (FastAPI)
- **FastAPI** REST API serving concept data and graph information
- **Dynamic concept loading** via Python module discovery
- **Three distance metrics** for graph construction
- **TF-IDF embeddings** with optional transformer support
- **Graph caching** for performance

### Frontend (React + Vite)
- **React 18** for UI components
- **vis-network** for interactive graph visualization
- **Responsive design** with concept detail drawer
- **Real-time search** with similarity scoring

## Dev Setup

### Backend

```bash
cd backend
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Unix/MacOS:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API will be available at `http://localhost:8000`

### Frontend

```bash
cd frontend/web
npm install
npm run dev
```

Web app will be available at `http://localhost:5173`

## Docker

Build and run the backend API in Docker:

```bash
cd backend
docker build -t nlp-learner-api .
docker run -p 8000:8000 nlp-learner-api
```

## Testing

Run tests from the project root:

```bash
pip install pytest
pytest -q
```

Run specific test file:

```bash
pytest tests/test_tokenization.py -v
```

## API Endpoints

- `GET /health` - Health check
- `GET /concepts` - List all concepts (id, title, summary)
- `GET /concepts/{concept_id}` - Get full concept details
- `GET /graph?metric=<euclidean|manhattan|hamming>` - Get graph data with specified distance metric
- `POST /search` - Search concepts by text query (body: `{"q": "search text"}`)

## Adding New Concepts

1. Create a new file in `backend/app/concepts/` (e.g., `my_concept.py`)
2. Define a `CONCEPT` dictionary with required fields:

```python
CONCEPT = {
    "id": "my_concept",
    "title": "My NLP Concept",
    "summary": "Brief one-line description",
    "tutorial": """<h2>Title</h2><p>HTML tutorial content...</p>""",
    "code": {
        "python": """# Runnable Python code example"""
    },
    "demo": {
        "inputs": {"text": "default input"},
        "run": "function_name(text)"
    }
}
```

3. Restart the backend - your concept will be auto-discovered and added to the graph

## Concept Categories

The app includes concepts covering:

- **Introduction**: Overview, history, NLP pipeline
- **Applications**: Machine translation, sentiment analysis, NER, QA, etc.
- **Preprocessing**: Tokenization, stemming, lemmatization
- **Corpora**: NLTK, corpus analysis, frequency distributions
- **N-grams**: Language models, perplexity
- **Smoothing**: Laplace, Good-Turing
- **POS Tagging**: Rule-based, HMM, Brill, MaxEnt/CRF
- **Parsing**: Top-down, bottom-up, CYK algorithm
- **Semantics**: Lexical semantics, WordNet, lexeme relations
- **WSD**: Lesk algorithm, supervised approaches
- **Discourse**: Pragmatics, anaphora resolution, coreference

## Distance Metrics

The graph uses three distance metrics to compute concept similarity:

- **Euclidean**: L2 norm on dense TF-IDF vectors (geometric distance)
- **Manhattan**: L1 norm on dense TF-IDF vectors (city block distance)
- **Hamming**: Normalized bit difference on binary vectors (proportion of differing features)

All distances are normalized to [0, 1]. The graph is sparsified using k-NN (k=3) to show only the most relevant connections.

## Extending the Embeddings

To swap TF-IDF for transformer-based embeddings:

1. Modify `backend/app/embeddings.py`
2. Implement a new embedding class (e.g., using `sentence-transformers`)
3. Update `EmbeddingModel` to use the new approach
4. Distance metrics remain unchanged

Example:

```python
from sentence_transformers import SentenceTransformer

class TransformerEmbeddingModel:
    def __init__(self, docs):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.matrix = self.model.encode(docs)

    def vectors(self):
        return self.matrix
```

## Technologies

**Backend:**
- FastAPI 0.115.0
- scikit-learn 1.5.2
- NetworkX 3.3
- NumPy 1.26.4
- Python 3.11+

**Frontend:**
- React 18.2.0
- Vite 5.4.0
- vis-network 9.1.9

## License

MIT

## Contributing

Contributions welcome! To add new concepts, improve existing tutorials, or enhance the visualization, please:

1. Fork the repository
2. Create a feature branch
3. Add your changes
4. Test thoroughly
5. Submit a pull request

## Roadmap

- [ ] Add more advanced NLP concepts (transformers, attention, etc.)
- [ ] Implement interactive demos that run code in the browser
- [ ] Add user notes/bookmarks with persistence
- [ ] Support for additional distance metrics (cosine, Jaccard)
- [ ] Multi-language support for tutorials
- [ ] Export/import concept collections
