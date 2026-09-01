# Retrieval-Augmented Generation for QA Knowledge

Three RAG implementations demonstrate how retrieval design affects AI answer quality and test-artifact discovery.

| Component | Focus | Evidence in repository |
| --- | --- | --- |
| `Basic_RAG_EXPLAIN/` | PDF-based RAG | Flask app, ingestion script, source PRD, ChromaDB-oriented workflow |
| `Advance_RAG_EXPLAIN/` | Hybrid retrieval | FastAPI-style application modules for dense/sparse retrieval, Qdrant storage, re-ranking, and query rewriting |
| `LangFlows_RAG/` | Low-code QA retrieval | LangFlow export plus a 100-row test-case corpus |

## QA relevance

RAG quality is not only a generation problem. These examples make chunking, embeddings, retrieval, re-ranking, metadata, and source context explicit so an evaluator can trace a weak answer to the appropriate stage.

## Runtime notes

The Basic and Advanced Python projects include `requirements.txt`. The LangFlow project is an importable flow and data sample. The top-level `rag_chunking.py` script demonstrates character-based chunking with overlap and a local embedding model via Ollama.
