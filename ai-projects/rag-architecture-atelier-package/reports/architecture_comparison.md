# Architecture comparison: Traditional RAG vs GraphRAG vs Agentic RAG

| Dimension | Traditional RAG | GraphRAG | Agentic RAG |
|---|---|---|---|
| Knowledge unit | Chunk | Entity + relation (+ community) | Whatever tools return |
| Retrieval | Similarity search | Traversal, community summaries | Loop: plan, retrieve, grade, rewrite |
| Strong at | Direct facts, paraphrase | Multi-hop, relationships, themes | Multi-step, multi-source |
| Typical failure | Plausible but irrelevant passage | Wrong entity merge, missing edge | Loops, over-trusting the grader |
| Cost drivers | Embedding, context tokens | Extraction, summaries, rebuilds | Many LLM calls per question |
| Needs | Chunker, embedder, index | Extractor, resolver, graph store | Planner, grader, tools, budgets |

## Evidence from the reference repo (MEASURED ON THIS DATASET; mock components; optimistic)
See `benchmark_results.md`. Overall correct: dense 0.38, hybrid+rerank 0.33, GraphRAG 0.62, Agentic 0.96, vector+graph fusion 0.54. The per-category breakdown, not the totals, is the lesson: each architecture fails on different question types.

Not measured anywhere in this package: real embedding or LLM quality, dollar cost, production latency, vector-database recall.
