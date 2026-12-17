# P01 — Traditional RAG Document Assistant

## Problem statement
Answer questions about a small enterprise document set with cited passages, respecting document permissions.

## Learning objectives
Chunk, embed, index, retrieve (hybrid + rerank), assemble context, generate a cited answer.

## Architecture diagram and data flow
`Document -> chunks -> embeddings -> vector index -> hybrid retrieval -> rerank -> prompt -> extractive mock LLM -> answer with citations`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: ingestion/, embeddings/, vector_rag/, security/. Entry point: `projects/P01_traditional_rag/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P01_traditional_rag/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P01_traditional_rag     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p01.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Facts cut across chunks; irrelevant but plausible answers when nothing relevant exists (see the CEO salary question: the assistant answers with the CEO's NAME).

## Debugging
Check which chunks were retrieved (`answer.trace['retrieved']`), then whether the right chunk existed in the index, then the ACL role.

## Security notes
Retrieved text is untrusted; ACLs filter before ranking; queries are validated.

## Performance considerations
Exact search is O(chunks); switch to an ANN index beyond tens of thousands of chunks.

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P01_traditional_rag/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P01_traditional_rag` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
