# P02 — GraphRAG Knowledge Explorer

## Problem statement
Turn documents into a knowledge graph and answer relationship and thematic questions.

## Learning objectives
Extract triples, resolve entities, build the graph, detect communities, run local and global search.

## Architecture diagram and data flow
`Chunks -> triples -> resolved graph -> communities + reports -> local (paths) / global (map-reduce) -> answer`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: graph_rag/. Entry point: `projects/P02_graphrag_explorer/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P02_graphrag_explorer/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P02_graphrag_explorer     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p02.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Rule-based extraction misses unseen phrasings; entity resolution merges wrong entities; communities depend on the algorithm.

## Debugging
Inspect extracted triples against the source sentence (provenance chunk id), then the alias table, then the community members.

## Security notes
Graph answers can leak restricted facts: provenance chunks are ACL-filtered.

## Performance considerations
Graph build cost grows with corpus size; global search needs community reports kept fresh.

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P02_graphrag_explorer/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P02_graphrag_explorer` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
