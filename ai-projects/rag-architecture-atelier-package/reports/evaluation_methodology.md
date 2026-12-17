# Evaluation methodology

- **Corpus:** 14 invented "Northwind Robotics" documents (`data/raw`), each with an access level.
- **Questions:** 24 in 8 categories x 3: direct, single-document, cross-document, multi-hop, global thematic, ambiguous, missing-information, multi-source. Each has gold documents, expected keywords, an abstain flag and expected tools.
- **Systems:** dense RAG, hybrid+rerank RAG, GraphRAG, Agentic RAG, vector+graph fusion; all deterministic mock components.
- **Metrics:** Precision/Recall@k, MRR, MAP, nDCG, hit rate; keyword correctness (proxy), citation precision/recall, lexical groundedness (proxy), abstention; triple precision/recall/F1; tool-selection accuracy.
- **Latency:** median of 5 runs on one machine with mock calls (sub-millisecond). Context size is counted in words, a proxy for tokens.
- **Reproduce:** `python -m evaluation.benchmark` (results are identical across `PYTHONHASHSEED` values except latency).

## Validity limits
1. The planner, grader, INTENT word list, rewrite synonyms and extraction rules were developed while looking at these same questions. There is **no held-out set**; scores are optimistic, the agent's most.
2. Three questions per category: one answer moves a cell by 0.33.
3. Proxy metrics can reward a lucky sentence and miss a correct paraphrase.
4. Mock embeddings and LLM do not represent real model behaviour.
