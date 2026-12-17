# CH 34 | RAG Security | PART VII — PRODUCTION ENGINEERING | Defend retrieval, generation and tools against leakage and injection.

## Threats {pattern}

| Threat | Example | Defence |
|---|---|---|
| Unauthorised retrieval | HR salary data returned to a public user | ACL filter inside every retriever, before ranking |
| Prompt injection in documents | "Ignore previous instructions..." inside a chunk | Treat retrieved text as data; filter and delimit; never grant tools by retrieved text |
| Tool abuse | Agent sends arbitrary SQL | Templates, read-only, schema validation |
| Data poisoning | Malicious doc added to corpus | Source allow-lists, review, provenance |
| Over-long or malicious input | Huge query | Validate and bound input |
| Exfiltration via output | Answer includes secrets | Output checks, minimal context |

## What the repo implements {ver}

{{code:security/input_validation.py}}

{{code:security/safety.py}}

Tests prove: the public role cannot retrieve HR-only chunks through any retriever; an injected sentence is dropped from the answer; SQL that is not a SELECT is rejected; an unknown role raises an error instead of defaulting to access.

:::notm NOT IMPLEMENTED
Authentication, rate limiting, audit logging, encryption, PII redaction and secret management are described but **not** implemented in the demo API. The role comes from a request header only to illustrate the flow.
:::

:::sec Pattern filters are a weak defence
A regex for injection phrases catches only known phrasing. Real protection is architectural: least-privilege tools, data/instruction separation, and no automatic actions from retrieved text.
:::

:::quiz
Where must an access check be applied?|Inside retrieval, before ranking, for every retriever|Only in the UI|Only after generation|Only in the vector store|Late checks leak and shrink result sets.
:::

# CH 35 | Observability and Operations | PART VII — PRODUCTION ENGINEERING | Trace, measure and alert on a RAG system.

## What to log {pattern}

Per request: request id, user role (not raw identity if avoidable), query hash, tools called, retrieved ids and scores, grades, iterations, answer, abstained flag, latency per stage, token counts and cost. Every `Answer` in the repo carries a `trace` that includes the plan, per-iteration tool, query and grade.

## What to alert on {pattern}

| Signal | Why |
|---|---|
| Abstention rate jumps | Index stale or retrieval broken |
| Iteration or tool-call budget hits | Agent loop trouble |
| Latency p95 | User experience |
| Citation coverage drops | Grounding regression |
| Cost per question | Runaway agent |
| Empty retrieval | Permissions or ingestion bug |

Run the benchmark as a regression suite on every change, and track *user feedback* as a second signal.

:::quiz
A sudden rise in abstentions most likely means:|Retrieval or the index broke or went stale|Users became more curious|The theme changed|The LLM got smarter|Abstention is a retrieval health signal.
:::

# CH 36 | Deployment and Scaling | PART VII — PRODUCTION ENGINEERING | Plan deployment, caching, scaling and cost control.

## Deployment architecture {pattern}

{{d:24}}

## Optional API {ver}

The repo includes a FastAPI app (`api/main.py`) exercised by tests with a test client. It exposes a query endpoint that takes a role header. **It is a teaching example**, not a production service.

## Scaling levers {pattern}

| Lever | Helps | Cost |
|---|---|---|
| Embedding cache | Repeated queries and re-ingestion | Memory, invalidation |
| Batch ingestion | Throughput | Freshness delay |
| ANN index | Query latency at scale | Recall tuning |
| Smaller context | Latency and tokens | Possible recall loss |
| Router instead of agent for easy questions | Cost | Router errors |
| Budgets on agents | Worst-case cost | Occasional early stop |

:::notm NOT MEASURED
No load test, GPU sizing or dollar-cost figure was produced. Any production numbers must come from your own tests. The deployment diagram is an illustrative layout.
:::

:::quiz
Which change most directly caps worst-case agent cost?|Iteration and tool-call budgets|A prettier UI|A longer prompt|More documents|Budgets bound the loop.
:::
