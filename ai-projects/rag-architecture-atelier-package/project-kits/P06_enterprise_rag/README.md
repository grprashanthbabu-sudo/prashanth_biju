# P06 — Enterprise RAG Architecture

## Problem statement
Show the production boundaries around the retrieval architectures: permissions, validation, tracing, evaluation and deployment.

## Learning objectives
Wire roles, input validation, error handling and the benchmark around the agent; optionally serve it with FastAPI.

## Architecture diagram and data flow
`Client -> API (auth role) -> validation -> agent/retriever (ACL) -> answer + trace -> evaluation/monitoring`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: security/, api/, evaluation/. Entry point: `projects/P06_enterprise_rag/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P06_enterprise_rag/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P06_enterprise_rag     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p06.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Role taken from a header in the demo API (production must use an authenticated identity); no rate limiting in the demo.

## Debugging
Compare `trace` with logs; re-run the benchmark after any change.

## Security notes
Least privilege per tool; untrusted retrieved text; audit logging is described but not implemented in the demo.

## Performance considerations
Cache embeddings, batch ingestion, scale readers horizontally.

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P06_enterprise_rag/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P06_enterprise_rag` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
