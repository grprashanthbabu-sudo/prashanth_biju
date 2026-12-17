# CH 18 | Agentic RAG Fundamentals | PART IV — TRACK C: AGENTIC RAG | Define Agentic RAG and separate it from a fixed pipeline with extra steps.

## What makes it agentic {fact}

A fixed RAG pipeline always runs the same steps. An **agentic** RAG system *decides* its steps at run time: it plans, chooses a tool, inspects the evidence, and either answers, retries differently, or stops. The defining feature is a **feedback loop with a stopping rule**, not the presence of an LLM.

{{d:16}}

| Property | Pipeline | Agentic |
|---|---|---|
| Control flow | Fixed | Decided per question |
| Tools | One retriever | Several, chosen by a router |
| Feedback | None | Evidence grading |
| Cost | Predictable | Variable, needs budgets |
| Failure | Wrong evidence | Wrong evidence, or looping, or over-trusting the grader |

:::warn Agent does not mean autonomous without limits
Every agent in this handbook has a maximum iteration count and a maximum tool-call count. An unbounded loop is a bug.
:::

:::quiz
What most clearly distinguishes agentic RAG from a pipeline?|It decides its next retrieval step from the evidence so far|It uses an LLM|It uses a vector database|It has more steps|Decision-making inside a bounded loop is the key.
:::

# CH 19 | The Agentic Retrieval Loop | PART IV — TRACK C: AGENTIC RAG | Walk through plan, retrieve, grade, rewrite, re-retrieve, synthesise, validate and stop.

## The loop, stage by stage {ver}

{{d:16}}

1. **Plan** the information needs. 2. **Retrieve** with a chosen tool. 3. **Grade** the evidence. 4. **Rewrite** the query if it is partial. 5. **Re-retrieve** or fall back to another tool. 6. **Synthesise** an answer. 7. **Validate** it against the evidence. 8. **Stop** when good enough, or when a budget runs out (then abstain).

{{code:agentic_rag/orchestrator.py}}

## Grading and rewriting {ver}

{{d:17}}

{{code:agentic_rag/grader.py}}

{{code:agentic_rag/query_rewriter.py}}

A real bug the tests caught: the first rewriter appended the same synonyms every iteration ("salary wage salary wage ..."), making queries longer without adding information. It now appends only words not already present.

## A real trace {ver}

The question "What is the salary of the chief executive officer?" cannot be answered from the corpus. The agent searches, grades `partial` (the focus term "pay" is missing), rewrites, grades `partial` again, falls back to the graph tool, grades `insufficient` and abstains.

{{out:P03_agentic_research}}

## Labs 9, 11 and 12 {sim}

{{lab:9}}

{{lab:11}}

{{lab:12}}

:::quiz
Why does the loop need an iteration budget?|To stop endless retrying and bound cost|To make answers longer|To hide errors|Because LLMs forget|Budgets bound latency and spend.
:::

# CH 20 | Agent State and Memory | PART IV — TRACK C: AGENTIC RAG | Separate working state, evidence ledger and long-term memory.

## What an agent remembers {pattern}

| Memory | Lives for | In the repo |
|---|---|---|
| Working state | One question | `AgentState`: plan, evidence, tried tools, counters |
| Evidence ledger | One question | De-duplicated evidence with provenance |
| Conversation memory | One session | Not implemented |
| Long-term memory | Across sessions | Not implemented |

{{code:agentic_rag/state.py}}

:::sec Memory is an attack surface
Anything an agent stores can later be retrieved and treated as instruction or fact. Store provenance, never store raw tool output as trusted knowledge, and expire it.
:::

:::quiz
Why keep an evidence ledger with provenance?|To cite, de-duplicate and audit what the answer rests on|To make prompts longer|To speed up embedding|Memory has no purpose|Auditability and citations depend on it.
:::

# CH 21 | Retrieval Tooling and Routing | PART IV — TRACK C: AGENTIC RAG | Register tools with schemas, validate arguments and route questions to the right tool.

## The tool registry {ver}

{{d:18}}

{{code:agentic_rag/tools.py}}

Rules visible in the code: arguments are validated against a schema before execution; errors are returned as `ToolResult` data (so the loop can react) rather than exceptions; SQL runs read-only from templates; web search exists but is **disabled by default**.

## The router {ver}

{{code:agentic_rag/router.py}}

The router is rule-based, an explicit simplification. In production you can use an LLM classifier, but it needs its own evaluation: tool-selection accuracy is a metric (Module 32).

## Lab 10: router {sim}

{{lab:10}}

:::sec Tool security
Tools are an agent's hands. Least privilege per tool, validated inputs, read-only data access by default, explicit approval for side effects, and treat every tool result as untrusted text.
:::

:::quiz
Why return tool errors as data instead of raising?|The loop can react by rewriting or switching tools|Exceptions are slow|Errors should be hidden|It is shorter|Structured errors let the agent recover.
:::

# CH 22 | Agentic RAG Orchestration | PART IV — TRACK C: AGENTIC RAG | Choose between a hand-written loop and a framework, and know what each gives you.

## Planning {ver}

{{code:agentic_rag/planner.py}}

## Hand-written loop or framework? {pattern}

The repo's loop is framework-independent, about 75 lines. Frameworks add persistence, streaming, visual graphs and a shared vocabulary.

:::note Verified against LangGraph documentation
**EXTERNAL EVIDENCE**, checked 2026-12-13 at [docs.langchain.com/oss/python/langgraph/graph-api](https://docs.langchain.com/oss/python/langgraph/graph-api): a LangGraph graph consists of **State** (a shared schema, usually a `TypedDict`), **Nodes** (functions that read state and return updates) and **Edges** (transitions). `StateGraph` is the builder; you add nodes and edges and call `compile()` before invoking. A minimal example from that page:

```python
from typing_extensions import TypedDict
from langgraph.graph import END, START, StateGraph

class State(TypedDict):
    text: str

def node_a(state: State):
    return {"text": state["text"] + "a"}

graph = (StateGraph(State).add_node("node_a", node_a)
         .add_edge(START, "node_a").add_edge("node_a", END).compile())
graph.invoke({"text": ""})   # {'text': 'a'}
```
This snippet is copied from the documentation and was **not run** in this project. The repo's plan-retrieve-grade loop maps naturally onto nodes plus a conditional edge, but that port was not built or tested.
:::

| Pattern | Use when |
|---|---|
| Hand-written loop | You want to understand it, small team, few tools |
| Graph framework | You need checkpointing, human approval steps, visual debugging |
| Multi-agent | Roles truly differ; otherwise one agent with tools is simpler |

:::quiz
What is the main reason to prefer one agent with tools over many agents?|Less coordination cost and fewer failure points|Agents cannot communicate|Many agents are always slower than one|Tools do not exist for many agents|Add agents only when roles need separation.
:::

# CH 23 | Agentic RAG Implementation | PART IV — TRACK C: AGENTIC RAG | Build and test a multi-source agent that cites its evidence and stops within limits.

## Multi-source questions {ver}

"Which project has the largest budget and which service does it depend on?" needs a SQL answer (Cedar, 6.5) and then a graph hop (Cedar depends on Vision Service). No single retriever can answer it; the agent binds the first result into the second query.

{{out:P05_multisource_agent}}

## Measured results {meas}

{{bench:overall}}

{{bench:category}}

The agent reached 0.96 overall (23 of 24) at the highest latency (median 0.73 ms in mock mode) and context size. Its one failure, the *global* question "most central teams", is an honest one: the community reports did not surface the right ranking.

:::warn The agent's score is the least trustworthy
Its planner, grader, INTENT word list and rewriter were all developed while iterating on these 24 questions. Treat 0.96 as an upper bound that shows the loop *can* work, and run a held-out set before believing it.
:::

## Lab 11 {sim}

{{lab:11}}

:::quiz
Why is the agent's 0.96 optimistic?|Its rules were tuned on the same 24 questions|Agents always score high|The benchmark is secret|Latency was ignored|No held-out set was used.
:::
