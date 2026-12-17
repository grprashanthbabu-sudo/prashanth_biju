# CH 29 | Retrieval Evaluation | PART VI — EVALUATION AND BENCHMARKING | Compute precision, recall, MRR, MAP and nDCG and know what each hides.

## Metrics {ver}

| Metric | Question it answers |
|---|---|
| Precision@k | Of the k items returned, how many are relevant? |
| Recall@k | Of all relevant items, how many were in the top k? |
| Hit rate@k | Did at least one relevant item appear? |
| MRR | How high is the first relevant item? |
| MAP | Average precision across ranks |
| nDCG@k | Ranking quality with graded relevance |

{{code:evaluation/retrieval_metrics.py}}

:::calc Worked example
Relevant = {A, B}. Retrieved top 4 = [C, A, D, B]. Precision@4 = 2/4 = 0.50. Recall@4 = 2/2 = 1.00. Reciprocal rank = 1/2 = 0.50 (first relevant at rank 2). Average precision = (1/2 + 2/4) / 2 = 0.50.
:::

:::quiz
Relevant {A,B}; retrieved [C,A,D,B]. What is MRR for this query?|0.5|1.0|0.25|0.75|First relevant item is at rank 2.
:::

# CH 30 | Answer Evaluation | PART VI — EVALUATION AND BENCHMARKING | Evaluate correctness, citations, groundedness and abstention.

## Metrics used here {ver}

{{code:evaluation/answer_metrics.py}}

- **Keyword correctness** is a *proxy*: the answer contains the expected keywords. It can reward a lucky sentence and miss a correct paraphrase.
- **Citation precision/recall** checks cited chunk ids against gold documents.
- **Groundedness (lexical)** measures overlap between answer and evidence. A real system uses entailment or an LLM judge, which must itself be validated.
- **Abstention** is scored: for missing-information questions the correct behaviour is "I cannot find this".

:::warn LLM-as-judge is not free of bias
If you use a model to grade answers, check it against human labels on a sample, and watch for position and verbosity bias. This repo does not use an LLM judge.
:::

:::quiz
Why score abstention explicitly?|A system that never refuses will confidently answer unanswerable questions|Abstention is always wrong|It reduces latency|It is a retrieval metric|Missing-information questions test honesty.
:::

# CH 31 | GraphRAG Evaluation | PART VI — EVALUATION AND BENCHMARKING | Measure extraction quality, graph validity and path correctness.

## Graph metrics {ver}

{{code:evaluation/graph_metrics.py}}

Triple precision/recall/F1 compare extracted triples with a gold list. Beyond that, check: duplicate-entity rate, orphan nodes, path validity (every edge has provenance), and community coherence (do members share a theme?). Sample and review by hand.

{{bench:extraction}}

:::quiz
What does triple recall measure?|Share of gold facts the extractor found|Share of extracted facts that are correct|Graph density|Query speed|Recall is about missing facts.
:::

# CH 32 | Agentic RAG Evaluation | PART VI — EVALUATION AND BENCHMARKING | Evaluate decisions, not only final answers.

## Process metrics {ver}

{{code:evaluation/agent_metrics.py}}

Agents need *process* metrics as well as outcome metrics: tool-selection accuracy, iterations used, wasted tool calls, abstention correctness, budget exhaustion rate, and failure recovery (did a rewrite help?). Always read traces of failures, not only scores.

:::quiz
Which is a process metric for an agent?|Tool-selection accuracy|Answer length|Font size|Index size|It checks the decisions, not just the result.
:::

# CH 33 | Controlled Three-Way Benchmark | PART VI — EVALUATION AND BENCHMARKING | Run the same questions through every system and read the results with their limits.

## Design {ver}

Eight categories, three questions each: direct fact, single-document, cross-document, multi-hop, global thematic, ambiguous, missing-information, multi-source. Same corpus, same questions, five systems.

{{d:23}}

{{code:evaluation/benchmark.py#1-40}}

## Results {meas}

{{bench:overall}}

{{bench:category}}

## Lab 15: benchmark dashboard {meas}

The dashboard loads the repo's real result file (embedded) and lets you filter by category and system.

{{lab:15}}

## Limits you must read {notm}

:::warn What this benchmark does not show
1. **Synthetic corpus**: 14 invented documents.
2. **Tiny sample**: 3 questions per category; one question moves a cell by 0.33.
3. **Tuned on the test set**: the planner, grader, INTENT words, rewrite synonyms and extraction rules were developed while looking at these questions. No held-out set exists.
4. **Mock components**: no real embeddings or LLM, so paraphrase handling and answer quality are not represented.
5. **Proxy metrics**: keyword correctness and lexical groundedness.
6. **Latency**: median of 5 runs, one machine, sub-millisecond mock calls.
7. **Cost**: not measured. Context words are a proxy for tokens.
:::

:::quiz
What would most improve confidence in the agent's score?|A held-out question set written after freezing the system|More tuning on the same questions|A faster computer|A longer prompt|Held-out data tests generalisation.
:::
