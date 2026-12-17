# Known limitations

**Repo:** mock embedder (hashed words + tiny synonym table); extractive mock LLM; rule-based extraction written for the fixture; exact-scan vector index; Cypher generated but never executed on a database; web search disabled by default; no authentication, rate limiting, audit logging or PII redaction (the demo API trusts a role header); no conversation or long-term memory; the optional `SentenceTransformerEmbedder` was not run; Dockerfile and CI workflow are provided but were not built or executed.

**Evaluation:** tuned on the test questions, tiny sample, proxy metrics, mock latency, cost not measured (see `evaluation_methodology.md`).

**Handbook:** tested in Chromium (Playwright) only; no screen-reader, Firefox or Safari testing. Python code embedded from the repo is covered by the repo's tests; other snippets are illustrative. Framework facts (FAISS, GraphRAG, LangGraph, LlamaIndex, Neo4j) were checked against official pages on 2026-12-13 and none of those frameworks was executed. LangChain, Chroma and FastAPI specifics beyond what the repo's tests exercise were not verified and are not documented.

**Bug found late:** outputs of GraphRAG, the agent and the fusion system depended on Python's hash seed (networkx's undirected view iterates sets). Fixed with a sorted deterministic graph copy and a regression test; the first benchmark latencies were taken before the fix and were replaced.
