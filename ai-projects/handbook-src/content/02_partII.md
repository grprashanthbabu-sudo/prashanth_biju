# CH 7 | Traditional RAG Architecture | PART II — TRACK A: TRADITIONAL RAG | Trace one query through every step of a traditional RAG system.

## The nine steps {fact}

1. The user submits a query (with an identity).
2. The query is embedded.
3. The vector index returns nearest chunks.
4. Top-k chunks are ranked or filtered.
5. Context is assembled within a token budget.
6. A prompt is built with instructions and evidence.
7. The LLM generates.
8. The answer is returned with citations.
9. The trace is logged.

{{d:1}}

## The reference pipeline {ver}

{{code:vector_rag/pipeline.py}}

Run it: `python projects/P01_traditional_rag/run.py`.

{{out:P01_traditional_rag}}

## What traditional RAG gets wrong {meas}

The repo benchmark exposes the failure modes. Dense RAG scored 1.00 on *direct* questions and 0.00 on *cross-document*, *multi-hop* and *missing-information* questions.

{{bench:category}}

:::warn A real finding: plausible but wrong
Asked for the salary of the chief executive officer (not in the corpus), traditional RAG returned a sentence about the CEO (the name) because it shares terms, instead of abstaining. Similarity measures topical closeness, not whether the passage answers the question.
:::

:::quiz
Why can top-k similarity return a confident but irrelevant answer?|Similarity measures closeness in topic, not whether the text answers the question|Embeddings are random|The LLM ignores context|k is always too small|Related passages score well even when they lack the requested fact.
:::

# CH 8 | Retrieval Strategies | PART II — TRACK A: TRADITIONAL RAG | Compare dense, sparse and hybrid retrieval and fuse their results.

## Dense, sparse and hybrid {fact}

{{d:6}}

@@ATLAS 7|Dense, sparse and hybrid

{{d:7}}

## The reference code {ver}

{{code:vector_rag/retrieval.py#6-58}}

## Lab 3: retrieval comparison {sim}

{{lab:3}}

:::quiz
Why does RRF use ranks instead of raw scores?|Dense and BM25 scores are on different scales|Ranks are more accurate|Raw scores are secret|It is faster to sort|Rank positions need no score calibration.
:::

# CH 9 | Reranking and Context Engineering | PART II — TRACK A: TRADITIONAL RAG | Improve precision with reranking and build context that the model can use.

## Reranking {fact}

{{d:8}}

@@ATLAS 7|Reranking, context

{{code:vector_rag/reranking.py}}

## A measured surprise {meas}

In the repo benchmark, *hybrid + rerank* (0.33 overall) did **not** beat dense retrieval (0.38). With 14 documents, recall was already high (0.88 vs 0.84 document recall), so extra machinery had nothing to fix and its mock reranker's term-overlap preference slightly hurt two questions. Do not read this as "reranking does not help"; read it as "measure before adding stages".

{{bench:overall}}

## Lab 4: reranking {sim}

{{lab:4}}

:::quiz
When is reranking most likely to help?|When first-stage recall is good but precision is poor|When the corpus has 10 documents|When the index is empty|When permissions are wrong|Reranking reorders candidates, so it needs the right ones to be present.
:::

# CH 10 | Traditional RAG Implementation | PART II — TRACK A: TRADITIONAL RAG | Build, test and debug a complete traditional RAG assistant.

## Generation with citations {ver}

{{code:vector_rag/generation.py}}

The `MockLLM` is extractive: it picks supplied sentences that overlap the question, drops sentences that look like injected instructions, cites sources and abstains with "I cannot find this in the provided sources." when nothing qualifies. A real LLM needs the same contract in its prompt and a test that enforces it.

## Debugging checklist {pattern}

| Symptom | Check first |
|---|---|
| Wrong answer | Was the right chunk retrieved? Print the retrieved ids |
| Right chunk, wrong answer | Prompt, context order, model |
| Right doc never retrieved | Chunking, embedding, query wording, filters |
| Answer invented | Missing abstention rule or grounding check |
| Leak of restricted text | ACL applied after ranking, or not in every retriever |

## Project P01 {ver}

Build the document assistant in `projects/P01_traditional_rag/`. Its README lists objectives, run commands, failure modes and an acceptance checklist.

{{lab:3}}

:::quiz
The right document is in the index but never retrieved. What do you inspect first?|Chunking, embedding and query wording|The LLM temperature|The web server|The CSS|Retrieval failures are upstream of generation.
:::
