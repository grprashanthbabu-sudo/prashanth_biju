# CH P01 | Traditional RAG Document Assistant | HANDS-ON PROJECTS | Chunk, embed and index the 14 Northwind documents, answer permission-aware questions with citations, and reproduce the plausible-but-wrong CEO-salary failure.

## P01: brief and run {ver}

Chunk, embed and index the 14 Northwind documents, answer permission-aware questions with citations, and reproduce the plausible-but-wrong CEO-salary failure.

**Related modules:** 7, 8, 9, 10. **Folder:** `projects/P01_traditional_rag/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P01_traditional_rag/run.py
python -m pytest projects/P01_traditional_rag
```

{{out:P01_traditional_rag}}

## P01: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** Which retrieved chunk made the answer wrong when the CEO salary question was asked?

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

# CH P02 | GraphRAG Knowledge Explorer | HANDS-ON PROJECTS | Extract triples, resolve entities, build the graph, run local and global search and inspect provenance.

## P02: brief and run {ver}

Extract triples, resolve entities, build the graph, run local and global search and inspect provenance.

**Related modules:** 11-17. **Folder:** `projects/P02_graphrag_explorer/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P02_graphrag_explorer/run.py
python -m pytest projects/P02_graphrag_explorer
```

{{out:P02_graphrag_explorer}}

## P02: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** Find one question the graph answers that dense retrieval cannot, and one it cannot answer.

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

# CH P03 | Agentic RAG Research Assistant | HANDS-ON PROJECTS | Run the plan, retrieve, grade, rewrite, stop loop and read its trace, including a deliberate abstention.

## P03: brief and run {ver}

Run the plan, retrieve, grade, rewrite, stop loop and read its trace, including a deliberate abstention.

**Related modules:** 18-23. **Folder:** `projects/P03_agentic_research/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P03_agentic_research/run.py
python -m pytest projects/P03_agentic_research
```

{{out:P03_agentic_research}}

## P03: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** Change the iteration budget to 1 and explain how the trace changes.

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

# CH P04 | Hybrid Vector + Graph Retrieval | HANDS-ON PROJECTS | Fuse passage and graph evidence with RRF and compare with each retriever alone.

## P04: brief and run {ver}

Fuse passage and graph evidence with RRF and compare with each retriever alone.

**Related modules:** 24, 26. **Folder:** `projects/P04_hybrid_retrieval/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P04_hybrid_retrieval/run.py
python -m pytest projects/P04_hybrid_retrieval
```

{{out:P04_hybrid_retrieval}}

## P04: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** Find a question where fusion adds noise rather than value.

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

# CH P05 | Multi-Source Enterprise Research Agent | HANDS-ON PROJECTS | Answer questions needing SQL, a status API, the graph and documents, binding one step's result into the next.

## P05: brief and run {ver}

Answer questions needing SQL, a status API, the graph and documents, binding one step's result into the next.

**Related modules:** 21-23. **Folder:** `projects/P05_multisource_agent/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P05_multisource_agent/run.py
python -m pytest projects/P05_multisource_agent
```

{{out:P05_multisource_agent}}

## P05: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** Add a new SQL template and a test for it.

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

# CH P06 | Enterprise RAG Architecture | HANDS-ON PROJECTS | Wire roles, validation, error handling and evaluation around the agent, and review the architecture for gaps.

## P06: brief and run {ver}

Wire roles, validation, error handling and evaluation around the agent, and review the architecture for gaps.

**Related modules:** 34-36. **Folder:** `projects/P06_enterprise_rag/` with `README.md`, `run.py`, `expected_output.txt` and a test.

```bash
cd rag-architecture-atelier
python projects/P06_enterprise_rag/run.py
python -m pytest projects/P06_enterprise_rag
```

{{out:P06_enterprise_rag}}

## P06: acceptance checklist and extension {pattern}

- [ ] `run.py` runs offline and matches `expected_output.txt`
- [ ] The project test passes
- [ ] You can explain each trace line or evidence item
- [ ] Nothing in your write-up presents mock results as real-model results

**Exercise:** List three production features the demo lacks and design each.

:::notm Optional real-model extension
Swapping in a real embedding model or LLM is possible through `config/model_config.py` but was **not run** for this handbook. Re-measure everything if you do.
:::

