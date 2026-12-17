# CH 24 | Combining Vector RAG and GraphRAG | PART V — HYBRID ARCHITECTURES AND COMPARISON | Fuse passage and graph evidence and know when fusion is not enough.

## Parallel retrieval and fusion {ver}

{{d:19}}

{{code:hybrid/fusion.py}}

{{code:hybrid/retrieval_router.py}}

## What the benchmark says {meas}

The hybrid scored 0.54 overall: 1.00 on direct, cross-document and multi-hop questions, but 0.00 on global, ambiguous and missing-information questions. Fixed fusion adds both kinds of evidence and cannot tell which the question needs, so it neither abstains nor handles broad questions well. Fusion is a mechanism; a *decision* (router or agent) is what was missing.

{{bench:category}}

:::quiz
Why did simple fusion underperform the agent?|It cannot decide what evidence the question needs or when to abstain|Fusion is not implemented|Graphs hurt vectors|Latency was too low|Decisions need a router or grader.
:::

# CH 25 | Combining GraphRAG and Agentic RAG | PART V — HYBRID ARCHITECTURES AND COMPARISON | Use graph tools as part of an agent's toolbox.

## The agent chooses {pattern}

Instead of always running graph retrieval, the agent picks `graph_local`, `graph_global` or `vector_search` per question, grades the result and falls back. This is what produced the repo's best category scores.

:::example Example
Question: "Who leads the team that owns the Navigation Service?" The router picks `graph_local`; grade is `relevant` (all focus terms covered by the path); done in one iteration. For "What is the hardware warranty?" it picks `vector_search`.
:::

Graph tools also give the agent *explanations*: the path is the citation.

:::quiz
What does a graph tool add to an agent?|Relationship evidence and path-style citations|Faster embeddings|Free hosting|Less need for evaluation|Paths show how an answer was derived.
:::

# CH 26 | Full Hybrid Architecture | PART V — HYBRID ARCHITECTURES AND COMPARISON | Compose retrievers, router, agent, security and evaluation into one design.

## The full architecture {pattern}

{{d:20}}

## Components and their jobs {pattern}

| Layer | Job | Repo module |
|---|---|---|
| Edge | Identity, validation, rate limits | `security/`, `api/` |
| Orchestrator | Plan, route, grade, rewrite, stop | `agentic_rag/` |
| Retrievers | Passages, entities, communities | `vector_rag/`, `graph_rag/` |
| Structured tools | SQL, status API | `agentic_rag/tools.py` |
| Evaluation | Regression and benchmark | `evaluation/` |

## Lab 16: architecture builder {sim}

{{lab:16}}

:::quiz
Which control must apply in every retriever, not just one?|The permission filter|The prompt template|The logo|The log format|A single unfiltered retriever leaks restricted data.
:::

# CH 27 | RAG vs GraphRAG vs Agentic RAG | PART V — HYBRID ARCHITECTURES AND COMPARISON | Compare the three architectures on capability, cost, risk and maintenance.

## The comparison {pattern}

{{widget:compare}}

## Measured, with caveats {meas}

{{bench:overall}}

Latency here is the **median of 5 runs of a mock pipeline on one machine** (milliseconds, not seconds): useful for *ratios* (the agent is roughly 10 times slower than dense RAG here) and meaningless as absolute production numbers. Context words are a proxy for tokens, not billed usage.

## Lab 14: cost and latency calculator {illus}

The calculator below uses **assumptions you enter**. Defaults are illustrative, not measured prices or speeds.

{{lab:14}}

:::quiz
Why can the latency ratios from the repo not predict production latency?|Mock components run in sub-millisecond time on one machine|Latency never changes|Ratios are always wrong|The benchmark used a GPU|Real models and networks dominate real latency.
:::

# CH 28 | Architecture Selection Decision Tree | PART V — HYBRID ARCHITECTURES AND COMPARISON | Pick an architecture from your question mix, constraints and risk.

## Selecting an architecture {pattern}

{{d:22}}

## Decision tree {pattern}

:::tree
s1|Can most of your questions be answered from a single passage?|t|s2
t|=Start with Traditional RAG (hybrid retrieval plus a reranker if measured recall needs it). Measure before adding anything.
s2|Do key questions depend on relationships between entities (who owns what, what depends on what)?|s3|s4
s3|Is your data text that can be turned into reliable entities and relations?|g|s4
g|=Add GraphRAG (local search first). Budget for extraction quality review.
s4|Do you need corpus-wide summaries or themes?|g2|s5
g2|=Use GraphRAG global search with community reports, and plan for refresh when documents change.
s5|Do questions need several steps, several data sources or tools?|a|h
a|=Use Agentic RAG with budgets, grading and abstention.
h|=Use a hybrid: route by question type, and add an agent only for the hard minority.
:::

## Lab 13: architecture selection {sim}

{{lab:13}}

:::warn A tree is a starting point
Real decisions also depend on latency targets, budget, team skills and risk. Validate with your own question set.
:::

:::quiz
What is the sensible default when unsure?|Start simple, measure failures, then escalate|Start with a multi-agent system|Build a graph first|Skip evaluation|Escalate only for measured need.
:::
