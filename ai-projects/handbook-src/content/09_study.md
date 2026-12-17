# CH S | Study Center | STUDY CENTER | Compare, revise and test everything.

## Architecture comparisons {fact}

{{widget:compare}}

## Glossary {fact}

{{widget:glossary}}

## Interview questions {pattern}

:::qa When would you not use GraphRAG?
When questions are about single passages, when entities and relations are unreliable to extract, when the corpus changes too fast to keep the graph current, or when you cannot afford the build and review cost. Start with traditional RAG and measure which question types fail.
:::

:::qa Why did the hybrid vector-plus-graph system score lower than the agent in the repo benchmark?
Fixed fusion adds both evidence types but cannot choose what a question needs, cannot grade sufficiency and does not abstain. The agent adds those decisions. The agent score is also optimistic because it was tuned on the same questions.
:::

:::qa How do you stop an agentic RAG system from looping forever?
Hard iteration and tool-call budgets, a stop rule on sufficient evidence, an abstain path, and alerts when budgets are hit.
:::

:::qa How would you evaluate a RAG system honestly?
Use a held-out question set written after freezing the system, report per category, include missing-information and ambiguous questions, measure citations and abstention, and state the limits next to the numbers.
:::

:::qa How do you prevent data leakage in RAG?
Apply access control inside every retriever before ranking, copy permissions at ingestion and re-check at query time, restrict tools, and treat retrieved text as untrusted.
:::

## Final assessment {fact}

{{widget:assessment}}

## Verification log {ext}

Framework facts in this handbook were checked against official pages on 2026-12-13. Everything else about frameworks is **unverified** and deliberately omitted.

| Topic | Source | Verified |
|---|---|---|
| FAISS index types | [FAISS wiki: Faiss indexes](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) | Flat (exact), HNSW and IVF (approximate) |
| Microsoft GraphRAG | [microsoft.github.io/graphrag](https://microsoft.github.io/graphrag/) | Description, local and global search wording, community summaries |
| LangGraph | [Graph API docs](https://docs.langchain.com/oss/python/langgraph/graph-api) | State, Nodes, Edges, StateGraph, compile |
| LlamaIndex | [Property graph guide](https://developers.llamaindex.ai/python/framework/module_guides/indexing/lpg_index_guide/) | `PropertyGraphIndex.from_documents`, `as_retriever`, `as_query_engine` |
| Neo4j Cypher | [Cypher patterns](https://neo4j.com/docs/cypher-manual/current/patterns/index.html) | Node and relationship pattern syntax |
| Sentence Transformers | [sbert.net quickstart](https://sbert.net/docs/quickstart.html) | Only that a SentenceTransformer produces fixed-size embeddings; code not verified |

**Not verified, so not documented here:** LangChain, Chroma, FastAPI-specific behaviour beyond what the repo's tests exercise. None of the frameworks above was executed in this project.
