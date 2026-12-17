# RAG Architecture Atelier: reference repository

Traditional RAG, GraphRAG, Agentic RAG and a hybrid, implemented in plain Python and runnable **offline in deterministic mock mode** (no network, no credentials).

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -q                                    # unit, failure, security and project tests
python projects/P03_agentic_research/run.py            # try an architecture
python -m evaluation.benchmark                         # three-way benchmark -> reports/
```
Optional API: `pip install fastapi uvicorn httpx` then `uvicorn api.main:app`.

## What is real and what is mocked
| Component | In this repo | Real alternative (OPTIONAL, not tested here) |
|---|---|---|
| Embeddings | `MockEmbedder`: hashed bag-of-words with a tiny synonym table | `SentenceTransformerEmbedder`, an embedding API |
| LLM | `MockLLM`: extractive; selects and cites sentences | Your provider's chat API |
| Reranker | Term/bigram overlap | A cross-encoder model |
| Entity extraction | Regex rules written for the fixture | LLM extraction with a JSON schema + validation |
| Vector index | Exact NumPy cosine | FAISS, Chroma, a managed vector database |
| Graph store | NetworkX + JSON (+ generated Cypher text) | Neo4j |
| Planner / grader | Rules | LLM planner and grader (or LangGraph orchestration) |

Because the components are mocks, **benchmark numbers describe this tiny synthetic fixture only**. The rules and the INTENT word list were developed while looking at the 24 test questions, so the scores are optimistic.

## Layout
`ingestion/ embeddings/ vector_rag/ graph_rag/ agentic_rag/ hybrid/ evaluation/ security/ api/ tests/ projects/ data/ reports/`

## Projects
`projects/P01` ... `P06`, each with README, `run.py`, `expected_output.txt` and a test.
