# CH 0 | Welcome | START HERE | Orientation, evidence labels and how to use this handbook.

## The RAG Architecture Atelier {fact}

<div class="cover"><div class="eyebrow">Technical handbook &middot; offline &middot; 36 modules</div><h1>The RAG Architecture <em>Atelier</em></h1><p class="sub">Traditional RAG, GraphRAG and Agentic RAG: how each works, where each fails, how to build all three and how to choose between them. Every claim carries an evidence label, and the code and numbers come from a reference repository that actually runs.</p><div class="rule"></div></div>

<div class="pl-grid"><div class="plc k1"><h4>Traditional RAG</h4><p>Chunk, embed, similarity search, top-k, LLM. Fast and cheap; finds passages.</p></div><div class="plc k2"><h4>GraphRAG</h4><p>Extract entities and relations, build a graph and communities. Finds links and themes.</p></div><div class="plc k3"><h4>Agentic RAG</h4><p>Plan, retrieve, grade, rewrite, loop with tools and memory. Finds evidence until it is good enough.</p></div><div class="plc k4"><h4>Hybrid</h4><p>Combine them under a router or an agent, chosen by measured need.</p></div></div>

:::key What you will be able to do
- Explain each architecture's internals, and implement all three in plain Python.
- Choose an architecture from the question types you actually have, and justify it with measurements.
- Evaluate with the same questions across systems, and read the results honestly.
- Add security, observability and a deployment plan.
:::

{{widget:dashboard}}

## How to use this handbook {fact}

**Navigate** with the buttons, the arrow keys, or the contents panel. **Search** with `/` or `Ctrl/Cmd+K`. Press `?` for shortcuts. The theme button switches dark and light. Progress counts only pages you tick complete or quizzes you pass, and it is stored only in your browser.

**Colours.** The architectures keep one colour everywhere: <span class="pill4 k1">Traditional = coral</span> <span class="pill4 k2">Graph = champagne amber</span> <span class="pill4 k3">Agentic = blue</span> <span class="pill4 k4">Hybrid = gold</span>.

**Evidence labels.** Each page carries a badge so you can tell what kind of claim it makes:

{{widget:legend}}

:::warn Read this before trusting any number
The benchmark in this handbook runs on 14 invented documents and 24 questions with deterministic mock components. The planner, grader and extraction rules were tuned while looking at those same questions, so the scores, especially the agent's, are optimistic. They show *how to measure and what kinds of failure exist*, not how real systems rank. Module 33 says this again, next to the numbers.
:::

## The reference repository {ver}

Everything runnable lives in `rag-architecture-atelier/` (in the ZIP next to this file). Install and run:

```bash
pip install -r requirements.txt
python -m pytest -q                      # 65 tests
python -m evaluation.benchmark           # regenerates the benchmark tables
python projects/P03_agentic_research/run.py
```

| Component | In the repo | Real-world alternative (not tested here) |
|---|---|---|
| Embeddings | `MockEmbedder`, hashed words, 256 dims | Sentence Transformers or an embedding API |
| LLM | `MockLLM`, extractive and citing | A chat model |
| Reranker | Term and bigram overlap | A cross-encoder |
| Vector index | Exact NumPy cosine | FAISS, Chroma, managed vector DB |
| Graph | NetworkX `MultiDiGraph` + Cypher export | A graph database |
| Planner and grader | Rules | LLM planner, LangGraph |

Mock mode needs no network and no credentials. Swapping in real models is an extension this handbook describes but did not run.
