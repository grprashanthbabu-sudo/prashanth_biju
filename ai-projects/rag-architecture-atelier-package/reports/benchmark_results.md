# Benchmark results (MEASURED ON THIS DATASET)

Dataset: 14 synthetic documents, 24 questions (3 per category), deterministic MOCK components, no network. Latency is the median of 5 runs on one machine.
These numbers say nothing about real documents, real models or real workloads.
CAUTION: the mock planner, grader and extraction rules were developed while looking at these same 24 questions, so every score (the agent's most of all) is optimistic. Use a held-out question set before drawing conclusions.

| System | Overall correct | Doc recall | Median latency (ms) | Mean context words |
|---|---|---|---|---|
| Traditional RAG (dense) | 0.38 | 0.88 | 0.07 | 95 |
| Traditional RAG (hybrid+rerank) | 0.33 | 0.84 | 0.20 | 130 |
| GraphRAG | 0.62 | 0.55 | 0.30 | 104 |
| Agentic RAG | 0.96 | 0.88 | 0.73 | 134 |
| Hybrid vector+graph | 0.54 | 0.88 | 0.64 | 155 |

## Correct answers by category (fraction of 3)

| System | direct | single | cross | multihop | global | ambiguous | missing | multisource |
|---|---|---|---|---|---|---|---|---|
| Traditional RAG (dense) | 1.00 | 0.67 | 0.00 | 0.00 | 0.33 | 0.33 | 0.00 | 0.67 |
| Traditional RAG (hybrid+rerank) | 1.00 | 0.67 | 0.00 | 0.00 | 0.33 | 0.00 | 0.00 | 0.67 |
| GraphRAG | 0.33 | 0.33 | 1.00 | 1.00 | 0.67 | 1.00 | 0.67 | 0.00 |
| Agentic RAG | 1.00 | 1.00 | 1.00 | 1.00 | 0.67 | 1.00 | 1.00 | 1.00 |
| Hybrid vector+graph | 1.00 | 0.67 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.67 |

## Graph extraction vs gold triples: precision 1.00, recall 1.00, F1 1.00
The extraction rules were written for this fixture, so a high score is expected and is NOT evidence of how an extractor performs on unseen text.