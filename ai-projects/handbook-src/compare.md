## Traditional RAG vs GraphRAG | architecture
| Dimension | Traditional RAG | GraphRAG |
|---|---|---|
| Knowledge unit | Chunk | Entity and relation |
| Setup cost | Low | Higher: extraction, resolution, communities |
| Strong at | Direct facts, paraphrase | Multi-hop, relationships, themes |
| Typical failure | Irrelevant but plausible passage | Wrong merge, missing edge |
| Explainability | Cited passages | Cited paths |
## GraphRAG vs Agentic RAG | architecture
| Dimension | GraphRAG | Agentic RAG |
|---|---|---|
| What it is | A retrieval structure | A control loop over tools |
| Needs | Entity extraction | Planner, grader, tools, budgets |
| Latency | Moderate | Variable, highest |
| Risk | Extraction errors | Loops, over-trusting the grader |
| Relationship | Can be a tool of the agent | Can use graph, vector, SQL |
## Traditional RAG vs Agentic RAG | architecture
| Dimension | Traditional RAG | Agentic RAG |
|---|---|---|
| Control flow | Fixed | Chosen at run time |
| Retries | None | Rewrite and fall back |
| Abstention | Weak unless built in | Built into the loop |
| Cost | Predictable | Needs budgets |
## Dense vs sparse retrieval | retrieval
| Dimension | Dense | Sparse (BM25) |
|---|---|---|
| Matches | Meaning | Exact terms |
| Misses | Rare identifiers | Paraphrases |
| Needs | Embedding model | Inverted index |
## Local vs global search | graph
| Dimension | Local | Global |
|---|---|---|
| Question | About specific entities | About the whole corpus |
| Evidence | Neighbours and paths | Community reports |
| Cost | Low | High |
## Vector store vs graph store | storage
| Dimension | Vector store | Graph store |
|---|---|---|
| Query | Nearest neighbours | Pattern and path |
| Strength | Similarity | Relationships |
| Maintenance | Re-embed on change | Re-extract and re-resolve |
## Reranker vs bi-encoder retriever | retrieval
| Dimension | Bi-encoder | Cross-encoder reranker |
|---|---|---|
| Reads | Query and chunk separately | Query and chunk together |
| Speed | Fast | Slower |
| Use | First-stage recall | Second-stage precision |
## Router vs agent | agentic
| Dimension | Router | Agent |
|---|---|---|
| Decides | Once, up front | Repeatedly, from evidence |
| Feedback | None | Grading |
| Cost | Low | Higher |
## Fusion vs decision | hybrid
| Dimension | Fusion | Router or agent |
|---|---|---|
| Combines | Evidence lists | Tools by question type |
| Abstains | No | Yes, if built |
| Measured here | 0.54 | 0.96 (optimistic) |
