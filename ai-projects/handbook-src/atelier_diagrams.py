# 24 original SVG diagrams for The RAG Architecture Atelier (built on the shared flow() engine).
from diagrams import flow, esc
D = {}
LEG = [("c", "Traditional / vector"), ("a", "Graph"), ("p", "Agentic / LLM"), ("y", "Tools / memory"), ("o", "Decision / control"), ("g", "Output"), ("r", "Risk / failure"), ("l", "Neutral step")]
def F(n, title, nodes, edges, note, leg=None, seq=None, **kw):
    did = "a%02d" % n
    D[did] = flow(n, did, title, nodes, edges, legend=leg or LEG, note=note, seq=seq or [x[0] for x in nodes], **kw)

F(1, "Complete RAG architecture (offline indexing and online query)", [
 ("src", 0, 0, "Data sources", "l", "PDFs, wikis, tickets, databases. Everything starts as raw, messy data."),
 ("chk", 1, 0, "Parse + chunk", "c", "Extract text, clean it and split into retrievable units with metadata."),
 ("emb", 2, 0, "Embed", "c", "Turn each chunk into a vector with an embedding model."),
 ("idx", 3, 0, "Vector index", "c", "Stores vectors + metadata for nearest-neighbour search."),
 ("q", 0, 1, "User query", "l", "The question, plus the user's identity for access control."),
 ("qe", 1, 1, "Embed query", "c", "Must use the same embedding model as the index."),
 ("ret", 2, 1, "Retrieve top-k", "c", "Similarity search, optionally filtered by permissions."),
 ("ctx", 3, 1, "Rerank + build context", "o", "Reorder, de-duplicate and fit evidence into the context budget."),
 ("llm", 3, 2, "LLM generates", "p", "Writes an answer using only the supplied evidence."),
 ("ans", 2, 2, "Answer + citations", "g", "Returned with the chunks that support it."),
], [("src","chk"),("chk","emb"),("emb","idx"),("q","qe"),("qe","ret"),("idx","ret","search","dash"),("ret","ctx"),("ctx","llm"),("llm","ans")],
 "Top row runs offline (indexing), the rest runs per query. Every later architecture in this handbook changes one or both rows.", bw=150, gx=40)

F(2, "Traditional RAG ingestion pipeline", [
 ("l", 0, 0, "Load", "l", "Read files, APIs, databases. Record source, owner, date, access level."),
 ("p", 1, 0, "Parse + clean", "c", "Extract text and tables; strip boilerplate; fix encodings."),
 ("s", 2, 0, "Chunk", "c", "Split by structure then size, with overlap."),
 ("m", 3, 0, "Attach metadata", "o", "doc id, section, access level, version, timestamp."),
 ("e", 3, 1, "Embed (batch)", "c", "Batch for throughput; cache by content hash."),
 ("v", 2, 1, "Write to index", "c", "Upsert vectors and metadata; keep the id stable."),
 ("t", 1, 1, "Test queries", "g", "Smoke-test retrieval before trusting a new index."),
], [("l","p"),("p","s"),("s","m"),("m","e"),("e","v"),("v","t")],
 "Most RAG quality problems are born here: bad parsing, bad chunks or missing metadata cannot be fixed later by a better LLM.")

F(3, "Chunking visualisation: fixed windows with overlap", [
 ("d", 0, 0, "Document\n(sentences s1..s9)", "l", "A document is first split into sentences."),
 ("c1", 1, 0, "Chunk 1\ns1 s2 s3 s4", "c", "First window."),
 ("c2", 2, 0, "Chunk 2\ns4 s5 s6 s7", "c", "Overlaps chunk 1 by one sentence (s4)."),
 ("c3", 3, 0, "Chunk 3\ns7 s8 s9", "c", "Overlaps chunk 2 by s7."),
 ("rk", 1, 1, "Risk: answer split\nacross s3|s4", "r", "Without overlap a fact spanning a boundary is lost."),
 ("fx", 2, 1, "Fix: overlap or\nsentence-aware split", "g", "Overlap trades index size for fewer cut facts."),
], [("d","c1"),("c1","c2","overlap"),("c2","c3","overlap"),("c1","rk","","dash"),("rk","fx")],
 "Overlap prevents cut facts but duplicates text; Module 04 and Lab 1 let you measure the trade-off.")

F(4, "Embedding generation", [
 ("t", 0, 0, "Chunk text", "l", "Plain text of one chunk."),
 ("k", 1, 0, "Tokenise", "c", "Split into sub-word tokens."),
 ("m", 2, 0, "Embedding model", "p", "Encoder that maps tokens to a pooled vector."),
 ("v", 3, 0, "Vector\n[0.12, -0.40, ...]", "c", "A fixed-length list of numbers; position in meaning space."),
 ("n", 3, 1, "Normalise", "o", "Unit length so dot product equals cosine similarity."),
 ("s", 2, 1, "Store with chunk id", "c", "Vector plus metadata in the index."),
], [("t","k"),("k","m"),("m","v"),("v","n"),("n","s")],
 "In the reference repo MockEmbedder hashes words into 256 dimensions; a real model is learned, but the interface is identical.")

F(5, "Vector database indexing and search", [
 ("v", 0, 0, "Vectors", "c", "Chunk embeddings."),
 ("ix", 1, 0, "Build index\n(flat / HNSW / IVF)", "c", "Exact scan or an approximate nearest-neighbour structure."),
 ("st", 2, 0, "Index + metadata", "c", "Stored on disk or in memory."),
 ("qv", 0, 1, "Query vector", "l", "Embedded user question."),
 ("f", 1, 1, "Metadata filter", "o", "Apply access and date filters."),
 ("nn", 2, 1, "Nearest neighbours", "c", "Score by cosine / dot product."),
 ("tk", 3, 1, "Top-k chunks", "g", "Returned with scores."),
], [("v","ix"),("ix","st"),("qv","f"),("f","nn"),("st","nn","search","dash"),("nn","tk")],
 "Approximate indexes trade a little recall for a lot of speed; the repo uses an exact scan, which is fine at 14 documents.")

F(6, "Dense versus sparse retrieval", [
 ("q", 0, 1, "Query", "l", "The user question."),
 ("de", 1, 0, "Dense: embed query", "c", "Matches meaning, handles paraphrase."),
 ("dr", 2, 0, "Nearest vectors", "c", "May miss rare exact tokens such as part numbers."),
 ("sp", 1, 2, "Sparse: BM25 terms", "a", "Matches exact words and identifiers."),
 ("sr", 2, 2, "Inverted index lookup", "a", "May miss paraphrases."),
 ("o", 3, 1, "Candidate lists", "g", "Two ranked lists with different strengths."),
], [("q","de"),("de","dr"),("dr","o"),("q","sp"),("sp","sr"),("sr","o")],
 "Neither is better in general. Their errors differ, which is why hybrid retrieval exists.")

F(7, "Hybrid retrieval with Reciprocal Rank Fusion", [
 ("q", 0, 1, "Query", "l", "User question."),
 ("d", 1, 0, "Dense list", "c", "Ranked by cosine."),
 ("s", 1, 2, "BM25 list", "a", "Ranked by term score."),
 ("r", 2, 1, "RRF fusion\nscore = sum 1/(k+rank)", "o", "Uses ranks, not raw scores, so the two scales never need calibrating."),
 ("t", 3, 1, "Fused top-k", "g", "Chunks that rank well in either list rise."),
], [("q","d"),("q","s"),("d","r"),("s","r"),("r","t")],
 "RRF is implemented in vector_rag/retrieval.py and unit-tested.")

F(8, "Reranking pipeline", [
 ("q", 0, 0, "Query", "l", "User question."),
 ("r1", 1, 0, "Stage 1: fast recall\ntop 20-50", "c", "Cheap retriever casts a wide net."),
 ("r2", 2, 0, "Stage 2: reranker\nscores (query, chunk) pairs", "p", "Slower model that reads query and chunk together."),
 ("mm", 3, 0, "MMR diversity", "o", "Drops near-duplicates."),
 ("k", 3, 1, "Top 3-5 to LLM", "g", "Small, precise context."),
], [("q","r1"),("r1","r2"),("r2","mm"),("mm","k")],
 "Reranking improves precision but costs latency. The mock reranker in the repo is term overlap, not a neural model.")

F(9, "Knowledge graph fundamentals", [
 ("a", 0, 1, "Platform Team\n(Team)", "a", "A node with a type."),
 ("b", 1, 0, "Navigation Service\n(Service)", "a", "Another node."),
 ("c", 2, 1, "Project Atlas\n(Project)", "a", "A node that depends on the service."),
 ("p", 1, 2, "Sana Iqbal\n(Person)", "a", "A person who leads the team."),
], [("a","b","owns"),("c","b","depends_on"),("p","a","leads")],
 "Nodes are entities, edges are typed, directed relationships. Facts are triples: (subject, predicate, object).")

F(10, "Entity and relationship extraction", [
 ("t", 0, 0, "Sentence", "l", "'The Platform Team owns the Navigation Service.'"),
 ("n", 1, 0, "Find entities", "a", "Platform Team, Navigation Service."),
 ("r", 2, 0, "Find relation", "a", "'owns' maps to the owns predicate."),
 ("tr", 3, 0, "Triple + provenance", "g", "(Platform Team, owns, Navigation Service) from chunk d06#0."),
 ("v", 3, 1, "Validate", "o", "Reject unknown types or low-confidence triples."),
], [("t","n"),("n","r"),("r","tr"),("tr","v")],
 "Provenance (the source chunk) is what lets a graph answer cite evidence.")

F(11, "Knowledge graph construction", [
 ("c", 0, 0, "Chunks", "l", "Output of ingestion."),
 ("x", 1, 0, "Extract triples", "a", "Rules or an LLM with a schema."),
 ("er", 2, 0, "Resolve entities", "a", "Merge 'Dr Fernandes' and 'Lina Fernandes'."),
 ("vl", 3, 0, "Validate", "o", "Schema and duplicate checks."),
 ("g", 3, 1, "Build graph", "a", "MultiDiGraph with provenance on edges."),
 ("pr", 2, 1, "Persist", "g", "JSON or a graph database; export Cypher."),
], [("c","x"),("x","er"),("er","vl"),("vl","g"),("g","pr")],
 "Entity resolution is the step most often under-engineered. A wrong merge poisons every path through that node.")

F(12, "Community detection", [
 ("g", 0, 1, "Whole graph", "a", "All entities and relations."),
 ("cd", 1, 1, "Modularity\nclustering", "a", "Groups densely connected nodes."),
 ("c1", 2, 0, "Community A\n(warehouse)", "a", "A theme such as warehouse robotics."),
 ("c2", 2, 2, "Community B\n(medical)", "a", "Another theme."),
 ("rp", 3, 1, "Community reports", "g", "A short summary per community, used by global search."),
], [("g","cd"),("cd","c1"),("cd","c2"),("c1","rp"),("c2","rp")],
 "Detection is deterministic in the repo (greedy modularity). Real systems often use Leiden and LLM-written summaries.")

F(13, "GraphRAG local search", [
 ("q", 0, 1, "Question", "l", "Names specific entities."),
 ("el", 1, 1, "Link entities", "a", "Match 'Project Atlas' to a node."),
 ("tr", 2, 1, "Traverse\nneighbours / paths", "a", "Walk 1-3 hops."),
 ("ev", 3, 0, "Path + text evidence", "g", "Edges plus their source chunks."),
 ("an", 3, 2, "Answer with path", "g", "Cites the chain of facts."),
], [("q","el"),("el","tr"),("tr","ev"),("ev","an")],
 "Local search answers specific relationship questions. It needs the entity to be linkable.")

F(14, "GraphRAG global search (map-reduce over communities)", [
 ("q", 0, 1, "Broad question", "l", "'Which themes dominate?'"),
 ("cr", 1, 1, "Community reports", "a", "Pre-built summaries."),
 ("m1", 2, 0, "Map: partial answer 1", "p", "Each report answered independently."),
 ("m2", 2, 2, "Map: partial answer 2", "p", "Parallelisable."),
 ("rd", 3, 1, "Reduce: synthesise", "g", "Combine partial answers into one."),
], [("q","cr"),("cr","m1"),("cr","m2"),("m1","rd"),("m2","rd")],
 "Global search answers corpus-wide questions that no single passage contains. It is the most expensive mode.")

F(15, "Graph traversal and multi-hop reasoning", [
 ("q", 0, 1, "Who leads the team?", "l", "Question needing three hops."),
 ("a", 1, 1, "Project Atlas", "a", "Start node."),
 ("b", 2, 0, "Navigation Service", "a", "Hop 1: depends_on."),
 ("c", 3, 0, "Platform Team", "a", "Hop 2: owns."),
 ("d", 3, 2, "Sana Iqbal", "a", "Hop 3: leads."),
], [("q","a"),("a","b","depends_on"),("b","c","owner"),("c","d","leader")],
 "Vector search finds passages about each fact separately; traversal joins them. In the repo benchmark multi-hop is where RAG scores 0 and graph/agent score 1.00.", bw=170, gx=70)

F(16, "Agentic RAG planning loop", [
 ("pl", 0, 0, "Plan", "p", "Break the question into information needs."),
 ("rt", 1, 0, "Retrieve", "c", "Pick a tool and run it."),
 ("gr", 2, 0, "Grade evidence", "o", "Relevant, partial or insufficient?"),
 ("rw", 2, 1, "Rewrite / fall back", "p", "Add missing terms or switch tool."),
 ("sy", 3, 0, "Synthesise", "g", "Grounded answer with citations."),
 ("sp", 3, 1, "Stop: budget or abstain", "r", "Hard limits on iterations and tool calls."),
], [("pl","rt"),("rt","gr"),("gr","sy","good"),("gr","rw","gaps"),("rw","rt","retry","arc"),("rw","sp","", "dash")],
 "The loop is bounded. Without iteration and tool-call budgets an agent can run forever.")

F(17, "Evidence grading and query rewriting", [
 ("e", 0, 1, "Evidence", "l", "Retrieved items."),
 ("g", 1, 1, "Grade vs focus terms", "o", "Coverage of the question's key terms."),
 ("ok", 2, 0, "relevant -> answer", "g", "Full coverage on one item."),
 ("pa", 2, 1, "partial -> rewrite", "p", "Append missing synonyms (not already present)."),
 ("in", 2, 2, "insufficient -> fallback / abstain", "r", "Try another tool, then abstain."),
], [("e","g"),("g","ok"),("g","pa"),("g","in")],
 "Grader and rewriter are rule-based in the repo and every decision is visible in the trace.", bw=170)

F(18, "Agent retrieval tool selection", [
 ("q", 0, 1, "Question", "l", "Incoming task."),
 ("rt", 1, 1, "Router", "o", "Chooses a tool by question type."),
 ("v", 2, 0, "vector_search", "c", "Passages."),
 ("g", 2, 1, "graph_local/global", "a", "Relationships and themes."),
 ("s", 2, 2, "sql_query", "y", "Read-only templated SQL for numbers."),
 ("a", 3, 0, "api_status", "y", "Live service status."),
 ("w", 3, 2, "web_search (opt-in)", "r", "Opt-in, untrusted."),
], [("q","rt"),("rt","v"),("rt","g"),("rt","s"),("v","a","", "dash"),("s","w","", "dash")],
 "Tools are registered with schemas; arguments are validated, and errors are returned as data, never raised into the loop.", bw=170)

F(19, "Hybrid vector and graph retrieval", [
 ("q", 0, 1, "Query", "l", "User question."),
 ("v", 1, 0, "Vector retrieval", "c", "Passages."),
 ("g", 1, 2, "Graph retrieval", "a", "Entity paths."),
 ("f", 2, 1, "Fuse + de-duplicate", "o", "RRF over both evidence lists."),
 ("l", 3, 1, "LLM answer", "p", "Cites chunks and graph paths."),
], [("q","v"),("q","g"),("v","f"),("g","f"),("f","l")],
 "Fusion adds context. In the repo benchmark the plain hybrid scored 0.54, below the agent, because fixed fusion cannot decide what the question needs.")

F(20, "Full enterprise Agentic RAG architecture", [
 ("u", 0, 0, "Client + identity", "l", "Authenticated user and role."),
 ("ap", 1, 0, "API gateway\nvalidate + rate limit", "o", "Input validation and injection filter."),
 ("ag", 2, 0, "Agent orchestrator", "p", "Plan, route, grade, rewrite, stop."),
 ("vt", 3, 0, "Vector store", "c", "ACL-filtered passages."),
 ("kg", 3, 1, "Knowledge graph", "a", "Entities, paths, communities."),
 ("db", 3, 2, "SQL / APIs", "y", "Structured sources."),
 ("mm", 2, 1, "State + memory", "y", "Evidence ledger and budgets."),
 ("an", 1, 1, "Answer + citations", "g", "Grounded response and trace."),
 ("ob", 1, 2, "Logs, traces, evals", "o", "Observability and regression tests."),
], [("u","ap"),("ap","ag"),("ag","vt"),("ag","kg"),("ag","db"),("ag","mm","", "dash"),("ag","an"),("an","ob","", "dash")],
 "The same permission filter must apply in every retriever, and retrieved text is always treated as untrusted data.")

F(21, "Traditional RAG vs GraphRAG vs Agentic RAG", [
 ("t0", 0, 0, "Traditional RAG", "c", "Chunk, embed, similarity search, top-k, LLM."),
 ("t1", 1, 0, "Passages by similarity", "c", "Best for direct and single-document questions."),
 ("g0", 0, 1, "GraphRAG", "a", "Extract entities and relations, build a graph and communities."),
 ("g1", 1, 1, "Paths + community summaries", "a", "Best for relationships and global themes."),
 ("a0", 0, 2, "Agentic RAG", "p", "Plan, retrieve, grade, rewrite in a loop with tools and memory."),
 ("a1", 1, 2, "Iterative, multi-tool evidence", "p", "Best for complex, multi-source tasks."),
 ("o", 2, 1, "Grounded answer", "g", "All three end in an LLM answer; they differ in how evidence is found."),
], [("t0","t1"),("g0","g1"),("a0","a1"),("t1","o"),("g1","o"),("a1","o")],
 "One row per architecture, matching the source infographic. Compare latency, cost and capability in Module 27.", bw=190)

F(22, "Architecture selection decision tree", [
 ("q1", 0, 0, "Single fact?", "o", "If yes, start with Traditional RAG."),
 ("t", 1, 0, "Traditional RAG", "c", "Cheapest and fastest."),
 ("q2", 0, 1, "Relations or themes?", "o", "Needs links between entities or corpus-wide summaries."),
 ("g", 1, 1, "GraphRAG", "a", "Pay graph build cost."),
 ("q3", 0, 2, "Multi-step?", "o", "Needs planning and several tools."),
 ("a", 1, 2, "Agentic RAG", "p", "Pay latency and tokens."),
 ("h", 2, 2, "Hybrid", "g", "Combine when questions are mixed."),
], [("q1","t","yes"),("q1","q2","no"),("q2","g","yes"),("q2","q3","no"),("q3","a","yes"),("a","h","mixed","dash")],
 "Start simple and escalate only when a measured failure demands it. Module 28 has the interactive version.", bw=190)

F(23, "Evaluation and benchmarking pipeline", [
 ("qs", 0, 0, "Question set\n(gold docs, keywords)", "l", "24 questions in 8 categories."),
 ("sy", 1, 0, "Run each system", "p", "Same questions, same corpus."),
 ("ms", 2, 0, "Metrics", "o", "Recall, correctness, citations, grounding, latency, context size."),
 ("cm", 3, 0, "Compare by category", "g", "Tables and error analysis."),
 ("ho", 3, 1, "Held-out set", "r", "Needed before trusting any score; not yet built."),
 ("rp", 2, 1, "Report + limits", "g", "State caveats next to numbers."),
], [("qs","sy"),("sy","ms"),("ms","cm"),("cm","rp"),("rp","ho","", "dash")],
 "Scores in this handbook come from a tiny synthetic fixture developed alongside the system, so they are optimistic.")

F(24, "Production deployment architecture", [
 ("lb", 0, 0, "Load balancer + auth", "o", "TLS, identity."),
 ("ap", 1, 0, "RAG API (stateless)", "p", "Scale horizontally."),
 ("ca", 2, 0, "Cache", "y", "Embeddings and frequent answers."),
 ("vs", 3, 0, "Vector store", "c", "Replicated."),
 ("gs", 3, 1, "Graph store", "a", "Replicated."),
 ("jb", 2, 1, "Ingestion jobs", "l", "Batch, idempotent, versioned."),
 ("md", 1, 1, "Model gateway", "p", "Timeouts, retries, fallbacks."),
 ("ob", 0, 1, "Metrics, logs, traces", "o", "Dashboards and alerts."),
], [("lb","ap"),("ap","ca"),("ca","vs"),("ap","gs","", "dash"),("jb","vs"),("ap","md"),("ap","ob","", "dash")],
 "Illustrative reference layout, not a measured deployment. Sizing numbers must come from your own load tests.")
