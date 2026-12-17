# CH 1 | Understanding Retrieval-Augmented Generation | PART I — FOUNDATIONS OF RAG | Explain what RAG is, why it exists, and what the three architectures change.

## Why retrieval at all? {fact}

An LLM has fixed weights and a fixed training cut-off. It does not know your private documents, yesterday's incident, or this quarter's policy, and when it lacks a fact it may still produce a fluent guess. **Retrieval-Augmented Generation** puts the relevant evidence into the prompt at question time, so the model answers from supplied text and can cite it.

:::key The one-line definition
RAG = *find evidence*, then *generate from the evidence*. Every RAG architecture is a different answer to "how do we find the evidence?"
:::

{{d:1}}

Read Diagram 1 from left to right on the top row (indexing, offline) and then the bottom row (querying, online). The rest of the handbook is a tour of what can replace each box.

## The three architectures in one page {fact}

{{d:21}}

| | Traditional RAG | GraphRAG | Agentic RAG |
|---|---|---|---|
| Unit of knowledge | Chunk (passage) | Entity and relationship | Whatever its tools return |
| Retrieval | Similarity search | Graph traversal, community summaries | A loop that picks tools and checks results |
| Strong at | Direct facts in one place | Relationships, multi-hop, themes | Complex, multi-step, multi-source questions |
| Pays with | Misses links between passages | Graph build cost, extraction errors | Latency, tokens, complexity |
| Typical failure | Plausible but irrelevant passage | Wrong entity merge, missing edge | Runaway loops, over-confident grading |

:::note Conceptual diagram vs production system
The infographic that inspired this handbook is a *conceptual* picture. Real systems add permissions, caching, evaluation and monitoring (Modules 34-36). Treat the boxes as roles, not as required services.
:::

## What the measurements say (and do not say) {meas}

On the reference fixture, the three architectures fail on *different* question types. That, not the overall score, is the lesson.

{{bench:category}}

:::warn Small and optimistic
24 questions, 3 per category, developed together with the system. Differences between cells are illustrations. The held-out evaluation that would support a ranking was not run.
:::

:::quiz
Which statement best describes RAG?|Retrieve evidence at question time and generate the answer from it|Retrain the model on your documents every night|Store all documents inside the prompt permanently|Let the model memorise the corpus|RAG changes the prompt, not the model weights.
Which architecture is built around a loop that grades evidence and retries?|Agentic RAG|Traditional RAG|GraphRAG|None of them|Planning, grading and rewriting define the agentic variant.
:::

# CH 2 | LLM Fundamentals Required for RAG | PART I — FOUNDATIONS OF RAG | Know the model properties that shape every RAG design decision.

## Tokens, context window and cost {fact}

@@ATLAS 2|Tokens, vocabulary

## Context windows and inference {fact}

@@ATLAS 2|Context windows

## Hallucinations and why grounding helps {fact}

@@ATLAS 2|Hallucinations

:::interview Interview-ready
"Does a bigger context window remove the need for RAG?" No: you still pay per token and latency for everything you include, long contexts dilute attention on the relevant part, and permissions, freshness and citations still need a retrieval layer.
:::

:::quiz
Why is chunk size a cost decision as well as a quality decision?|Retrieved text is paid for as prompt tokens on every query|Smaller chunks make embeddings less accurate by definition|The LLM can only read one chunk|Chunk size changes the model weights|Context tokens are billed and add latency.
:::

# CH 3 | Data Sources and Ingestion | PART I — FOUNDATIONS OF RAG | Design an ingestion pipeline that preserves structure, metadata and permissions.

## Sources, formats and what breaks {fact}

Real corpora mix PDFs, HTML, wikis, tickets, slides, spreadsheets and databases. Each format loses something when flattened to text: tables collapse, headings vanish, scanned pages need OCR, and permissions live in a different system from the content.

| Source | Typical loss | Mitigation |
|---|---|---|
| PDF | Reading order, tables, headers and footers | Layout-aware parser; strip repeated headers |
| HTML / wiki | Navigation noise, duplicated menus | Extract main content; keep headings |
| Spreadsheets | Row/column meaning | Serialise rows with column names |
| Tickets and chat | Thread context | Keep thread id; group by thread |
| Databases | Joins, freshness | Use a SQL tool instead of embedding rows |

## Metadata and access control are part of ingestion {ver}

Each reference-repo document begins with an `access:` line (public, engineering or hr). The loader keeps it on every chunk so retrieval can filter on it **before** ranking. Filtering after ranking can leak the existence of restricted content and can leave you with fewer than k results.

{{code:ingestion/loaders.py}}

{{code:security/permissions.py}}

:::sec Security
Permissions must be copied at ingestion time and re-checked at query time. If the source system changes a user's access, your index must be re-synced or the check must call the source.
:::

## The pipeline and its tests {ver}

{{d:2}}

The repo ingestion pipeline loads documents, parses front matter, chunks, attaches metadata and indexes. Its test suite checks that metadata survives chunking and that every chunk keeps its document id.

:::quiz
Why attach access metadata to chunks at ingestion time?|So retrieval can filter by permission before ranking|So the LLM knows the author|To shorten the prompt|To improve embeddings|Filtering inside retrieval avoids leaking restricted evidence.
:::

# CH 4 | Chunking Engineering | PART I — FOUNDATIONS OF RAG | Choose and test a chunking strategy rather than copying a default.

## Strategies compared {fact}

| Strategy | How | Good for | Risk |
|---|---|---|---|
| Fixed window | N words with overlap | Uniform text, baseline | Cuts sentences and facts |
| Sentence-aware | Pack whole sentences up to a limit | Prose | Long sentences exceed limit |
| Structural | Split by headings or sections | Manuals, policies | Sections of very uneven size |
| Parent-child | Retrieve small, return the parent | Precision plus context | More storage and logic |
| Semantic | Split where meaning shifts | Long mixed documents | Needs embeddings at ingest; tune thresholds |

{{d:3}}

## The reference implementation {ver}

{{code:ingestion/chunking.py#13-52}}

The repo defaults are 40 words with 8 overlap. Those numbers fit 14 short documents; they are **not** recommended defaults for yours. Measure on your questions.

## Lab 1: chunking {sim}

{{lab:1}}

:::warn Common mistake
Choosing 512 tokens with 50 overlap because a tutorial did. Chunk size should follow the length of the evidence your questions need.
:::

:::quiz
What does overlap protect against?|A fact being cut across a chunk boundary|Slow embedding|Duplicate documents|Wrong permissions|Overlap repeats boundary text so split facts stay retrievable.
:::

# CH 5 | Embeddings | PART I — FOUNDATIONS OF RAG | Explain what an embedding is, how similarity is computed and what its limits are.

## Meaning as geometry {fact}

@@ATLAS 7|Embeddings, similarity

{{d:4}}

## The mock embedder, honestly {ver}

{{code:embeddings/provider.py#14-45}}

`MockEmbedder` hashes stemmed words (plus a small synonym table) into 256 dimensions. It captures lexical overlap and a few hand-written synonyms. It does **not** understand meaning, so every retrieval number in this handbook understates what a real embedding model does for paraphrases and overstates how clean the setup is.

## Lab 2: similarity {sim}

{{lab:2}}

:::quiz
Why must the query be embedded with the same model as the documents?|Vectors from different models live in different spaces|It is faster|It saves storage|Licences require it|Distances are only meaningful inside one embedding space.
:::

# CH 6 | Vector Databases | PART I — FOUNDATIONS OF RAG | Understand indexing, approximate search and metadata filtering.

## What a vector store does {fact}

A vector store keeps vectors with ids and metadata, and returns the k nearest to a query vector. **Exact** search compares to every vector. **Approximate** search (HNSW, IVF) trades some recall for speed.

{{d:5}}

:::note Verified against vendor documentation
**EXTERNAL EVIDENCE**, checked 2026-12-13 against the FAISS wiki page "Faiss indexes": `IndexFlatL2` is exact brute-force search; `IndexHNSWFlat` searches a Hierarchical Navigable Small World graph and is approximate (it can miss true nearest neighbours); `IndexIVFFlat` partitions vectors into inverted lists and scans only a subset. Source: [github.com/facebookresearch/faiss/wiki/Faiss-indexes](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes). This handbook did not run FAISS.
:::

## HNSW, intuitively {fact}

HNSW builds a layered graph. Upper layers are sparse long-range links; lower layers are dense. A query starts at the top, greedily hops to closer nodes, and descends. It is like finding a street by first choosing the city, then the district, then the street. Build parameters trade memory and build time for recall; query parameters trade latency for recall. Both must be tuned against **your** recall target.

## Choosing a store {pattern}

| Need | Lean toward |
|---|---|
| Prototype, under about 100k chunks | Exact search in memory (as in the repo) |
| Local app, simple persistence | An embedded store |
| Rich filters, multi-tenant, scale | A managed or server vector database |
| Already run a relational DB | A vector extension, if it meets your recall and latency targets |

:::notm NOT MEASURED
No vector database was benchmarked for this handbook. Do not read any recall or latency claim above as a measurement.
:::

:::quiz
What does an approximate index trade away?|Some recall for speed|Permissions for speed|Accuracy of the LLM|Nothing|ANN structures can miss true nearest neighbours.
:::
