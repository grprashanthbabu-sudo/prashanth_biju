# P04 — Hybrid Vector + Graph Retrieval

## Problem statement
Combine passage retrieval with graph traversal and compare against each alone.

## Learning objectives
Run vector and graph retrieval in parallel, fuse, de-duplicate and answer.

## Architecture diagram and data flow
`Query -> router -> {vector, graph_local | graph_global} -> fusion (RRF) -> LLM`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: hybrid/. Entry point: `projects/P04_hybrid_retrieval/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P04_hybrid_retrieval/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P04_hybrid_retrieval     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p04.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Fused context grows noisy; global questions routed to local search.

## Debugging
Print `answer.trace['plan']` and the fused evidence references.

## Security notes
Both retrievers must apply the same ACL filter.

## Performance considerations
Two retrievals per query; fusion adds little latency but extra context tokens.

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P04_hybrid_retrieval/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P04_hybrid_retrieval` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
