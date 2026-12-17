# MASTER PROMPT: "THE RAG ATLAS"
# A new-design, keyboard-navigable, single-file HTML handbook plus a working reference project for Retrieval-Augmented Generation, from basics to advanced

## 0. EXECUTION CONTRACT (READ FIRST)
This is a large software and teaching project. Do NOT try to produce it in one response, and never trade correctness or teaching depth for speed.

If you have a file system, shell and test runner (e.g. Claude Code): build it with the phases in Section 14, run real commands to verify each phase, save this brief unchanged as SPEC.md and re-read the sections relevant to each phase at its start, keep BUILD_STATE.md (phase status, counts, open issues), DECISIONS.md and KNOWN_ISSUES.md, never regenerate verified files, and STOP after each phase until I say "continue".
If you only have plain chat: say you are in MANUAL MODE, produce one phase per reply, output the real files for that phase, and mark every check you could not execute as NOT RUN. Never claim code, tests, installs, links or builds passed unless you actually ran them.

Before Phase 1, reply with: (1) the page outline from Section 4 as you understand it, (2) the image-derived facts from Section 2 in your own words, (3) any genuine ambiguity or error you found in the six images. Do not silently reinterpret or "fix" source content; flag it.

## 1. ROLE AND MISSION
Act as one team: principal AI/RAG architect, retrieval and search engineer, Python backend engineer, ML evaluation specialist, AI security engineer, technical educator, interaction designer and front-end engineer.
Mission: a learner with basic Python can finish this handbook able to design, build, test, evaluate, debug and explain a production-minded RAG system. "Implemented" never means "mentioned". For every capability in the CORE EIGHT (chunking, metadata filtering, dense retrieval, sparse retrieval, hybrid retrieval, reranking, grounding, evaluation) the handbook must provide ALL of: (a) teaching pages with a worked numeric example, (b) an interactive in-browser lab running the real algorithm, (c) working reference-project code, (d) automated tests, (e) a measured experiment result from actually running it, (f) a debugging page, (g) interview questions. The Implementation Matrix (Section 13) enforces this.

## 2. SOURCE OF TRUTH: THE SIX ATTACHED IMAGES
Look at the attached images. The transcription below is the minimum; if an image is unclear, ask. Refer to images by TITLE in every page and file (the sender's filenames do not follow this numbering). Save the six images in source_images/ in the repo for reference; never ship, embed or trace them in dist/.

IMAGE 1, "AI Engineer Roadmap: RAG" (Day 17), four parts:
1 What is RAG: retrieves relevant information from your documents (PDFs, notes, websites) and gives it to an LLM to generate grounded, accurate answers.
2 Key concepts: document loading (PDF, Docs, Text); text chunking; embeddings; vector database (FAISS, Chroma, Pinecone); similarity search; LLM (GPT, Claude, Gemini etc.); prompt engineering (use retrieved context); sources and citations.
3 Pipeline, 9 steps: Load documents → Split into chunks (small, overlapping) → Create embeddings → Store in vector DB → Embed user query → Retrieve relevant chunks (similarity search) → Add context to prompt → LLM generates answer (grounded, using only retrieved content) → Show answer with sources.
4 Real-world projects: Chat with PDFs; Company Knowledge Assistant (internal data); AI Research Paper Search; Handwritten Notes Q&A (with OCR); Customer Support Bot (your own data). Outcomes: build a RAG chatbot, use your own data, reduce hallucinations, give accurate and up-to-date answers, create a job-ready project.

IMAGE 2, "RAG Project Structure: Example": rag_project/ with README.md (description, setup, how to run, architecture), requirements.txt, .env (API keys, never pushed to GitHub), .gitignore, config.yaml (models, chunk size, DB settings), src/ingestion/{__init__,loader}.py (load PDFs, CSVs, websites), src/chunking/chunker.py, src/embeddings/embedder.py, src/vectordb/vector_store.py (ChromaDB, Pinecone, FAISS), src/retrieval/retriever.py (similarity search), src/prompts/prompt_templates.py, src/llm/llm_client.py (OpenAI, Claude, Gemini etc.), src/api/routes.py (FastAPI / Flask), src/utils/helpers.py, tests/test_app.py, logs/ (debugging and monitoring), main.py (entry point). Key takeaways: clean structure makes projects scalable and maintainable; easy team collaboration and onboarding. Tip: keep configuration, prompts and secrets separate from code.

IMAGE 3, "RAG Design Patterns (You must know in 2026)": seven patterns: Native RAG (documents → chunks → embedding model → vector DB → prompt template → generative model, with query and context); Retrieve-and-rerank (adds a reranker model producing re-ranked context); Multimodal RAG (multimodal documents, multimodal embedding model, multimodal generative model); Graph RAG (LLM graph generator, graph database); Hybrid RAG (vector DB and graph DB together); Agentic RAG (Router) (an AI agent chooses among embedding/vector paths); Agent RAG, Multi-Agent (query → AI agent → several AI agents → vector search engines A and B, web search, Slack, Gmail → generative model).

IMAGE 4, "RAG vs GraphRAG vs Agentic RAG":
RAG: embedding model → vector DB (top-k similar chunks) → prompt builder → LLM → answer; same fixed steps for every question; built ahead of time (Docs→Chunk→Embed→Vector DB); best for quick fact lookups; trade-off: misses links that span documents.
GraphRAG: entity finder → knowledge graph (local search follows links to related entities) → community summaries (global search over pre-built summaries for big-picture asks) → prompt builder (entities, relations, summaries) → LLM (connects facts across documents) → answer for multi-hop questions; built ahead of time (Docs→LLM extracts→Graph→Communities); best for multi-hop and whole-corpus questions; trade-off: costly indexing, an LLM reads every chunk.
Agentic RAG: agent (plans which sources/tools) → tools (vector and graph search are two) → evidence → evaluator (does evidence answer the task?) → memory (optional) → LLM writes answer from evidence → answer sent once evidence is enough or steps run out; decided at query time (Plan→Act→Check→Repeat); best for multi-step, multi-source tasks; trade-off: slower, more LLM calls per question.

IMAGE 5, "How Vector Databases Store & Search" (8 steps): 1 raw data (PDFs, docs, web pages, tickets); 2 chunking (small overlapping parts); 3 embedding (model turns each chunk into a vector); 4 index + store (vectors + metadata in HNSW / IVF); 5 user query ("How do I reset my password?"); 6 embed query (the SAME model makes the query vector); 7 ANN search (nearest vectors by cosine similarity); 8 top-K results (best chunks + filters sent to the LLM). STORE happens once; SEARCH happens every query. Similar meaning = nearby vectors.

IMAGE 6, "Hybrid Search Pipeline for RAG": query "What are the benefits of Hybrid Search in RAG?" → query processing → two branches. Vector (semantic): embedding → vector database (Annoy/Faiss) → cosine similarity / L2 → dense results with scores like 0.95, 0.92. Keyword (lexical): tokenisation and stop words → keyword index → BM25 / TF-IDF → sparse results with scores like 34.5, 31.2. Then RRF fusion, Score(d) = Σ over rankers 1 / (k + Rank(d, r)) → merged ranked list → reranker (cross-encoder / LLM, final scoring with contextual understanding) → final ranked results with scores like 0.98, 0.96.

KNOWN ISSUES IN THE IMAGES (handle explicitly, and say so in the handbook):
a) Image 6's BM25 formula box is garbled and is not BM25. Teach the correct formula: score(D,Q) = Σ over query terms q of IDF(q) · f(q,D)·(k1+1) / ( f(q,D) + k1·(1 − b + b·|D|/avgdl) ), and state which IDF variant you use (e.g. ln(1 + (N − n + 0.5)/(n + 0.5))).
b) "Cosine similarity / L2" are not a pair of equals: cosine is a similarity (higher = closer), L2 is a distance (lower = closer). On unit-normalised vectors they give the same ranking because ||a − b||² = 2 − 2·cos(a, b). Teach this with a numeric proof.
c) The word "Hybrid" is overloaded: image 6 = dense + sparse retrieval ("hybrid search"); image 3 = vector + graph ("Hybrid RAG"). Add a dedicated disambiguation page and always say which you mean.
d) Scores in image 6 (0.95 vs 34.5) are on different scales; use that to motivate rank-based fusion (RRF) and normalisation. Treat all image numbers as ILLUSTRATIVE.
e) Image 3's Agent RAG connects to Slack and Gmail. Teach it as a pattern, run it mock-first, and cover permissions, private-data exposure and external-communication risk (the "lethal trifecta": private data + untrusted content + external communication).
f) The multimodal and OCR items need extra tools (a vision/multimodal model, an OCR engine). Label them REQUIRES LOCAL INSTALL or REQUIRES CREDENTIALS and provide a no-dependency fallback.
g) Image 4 says Agentic RAG is "decided at query time" while RAG and GraphRAG are "built ahead of time". That describes when the retrieval STRATEGY is chosen; agentic systems still query indexes built ahead of time. Teach this nuance.
h) Image 2 shows a .env file; the shipped kit contains .env.example only (never ship real secrets). State this deviation on the project-structure page.
i) Image 1 step 8 says the LLM answers "using only retrieved content". That is an instruction and a goal, not a guarantee; Chapter 13 must teach how to verify it.
j) Images 3 and 4 show Graph RAG and Agentic RAG as full architectures; the kit implements clearly badged SIMPLIFIED toy versions (src/patterns/) so the learner can run them, and the handbook says what the toys leave out.

## 3. DELIVERABLES
1) ONE standalone file: dist/RAG_Atlas.html
2) dist/rag_project/ (a real, runnable reference project) and dist/rag_project.zip (real contents, not placeholders)
3) dist/recipes/ (the five real-world project recipes from Image 1; Section 9)
HTML rules: all CSS, JS and SVG inline; ZERO external requests (no CDN, web fonts, remote images, analytics); system font stacks only; works offline in Chrome, Edge, Firefox and Safari; responsive 360px to 4K; prints cleanly to PDF. ESSENTIAL CONTENT IS STATIC HTML: with JavaScript disabled every page must still be readable in sequence, and a <noscript> note must say which enhancements are off. Outbound links to official docs are plain anchors with rel="noopener noreferrer" and never auto-load.
Budgets: total HTML target <= 6 MB. Keep large data (kit files, embeddings, results) in compact JSON blocks that are parsed lazily on first use. Report actual sizes at the end.

## 4. INFORMATION ARCHITECTURE: PARTS, CHAPTERS, SUB-TOPIC PAGES
The unit of reading is a PAGE = one sub-topic, one main idea. Target about 120-150 pages; the exact count is computed from the content and shown everywhere from that one source.
Part A Foundations
 1 What is RAG (the problem; offline vs online in one picture; RAG vs fine-tuning vs long context; when RAG is the wrong tool; the key vocabulary from Image 1 part 2)
 2 The pipeline, step by step (overview with data contracts, then one page per step of Image 1's 9 steps, each linking to its deep chapter; also the 8-step store/search view from Image 5 with the "STORE once / SEARCH every query" split)
Part B Build the index (offline half)
 3 Loading and parsing documents (PDF, DOCX, HTML, Markdown, CSV, tables, scans and OCR, cleaning, de-duplication, versioning, incremental ingestion, failed-document handling, capturing access rights at ingestion)
 4 CHUNKING [CORE] (why it matters; size trade-offs; fixed, recursive, sentence/paragraph, structure-aware by headings, semantic, parent-child, sliding window; overlap mathematics: step = size - overlap, chunk-count formula; token vs character sizing; tables and code; chunk metadata; the split-fact failure; evaluating chunking with an experiment; debugging page)
 5 Embeddings (what and why; dimensions; normalisation; cosine vs dot vs L2 with the equivalence proof; the same-model rule; model choice; versioning and drift; limits and truncation; multilingual)
 6 Vector databases and indexes (store vs search; flat/exact vs ANN; HNSW, IVF, PQ concepts; recall vs latency; persistence, scaling, backups; FAISS, Chroma, Pinecone, Qdrant, Weaviate, Milvus, pgvector and Annoy compared with when-to-choose and when-not)
 7 METADATA AND FILTERING [CORE] (schema design; extraction; filter types: equality, set, range, date; pre-filter vs post-filter vs filtered ANN and why post-filtering can return fewer than k or miss results; tenant and permission isolation enforced in code, never by the LLM; LLM-generated "self-query" filters and why they must be validated; versioning and recency; debugging page)
Part C Retrieve (online half)
 8 Dense retrieval (how it works, strengths, failure modes)
 9 SPARSE RETRIEVAL AND BM25 [CORE] (tokenisation, stop words, stemming, inverted index, TF-IDF, correct BM25 with k1 and b, worked example, limits; learned-sparse concepts as orientation only)
 10 DENSE VS SPARSE [CORE] (head-to-head on the same corpus: exact identifiers and error codes vs paraphrase and synonyms; a decision table; lab)
 11 HYBRID RETRIEVAL [CORE] (why combine; the overloaded word "Hybrid"; the score-scale problem; min-max and z-score normalisation vs Reciprocal Rank Fusion; the RRF formula and the role of k; weighted fusion and an alpha sweep; query processing, rewriting, multi-query, HyDE; when hybrid is not worth it; reproduce the Image 6 flow correctly)
 12 RERANKING [CORE] (why; bi-encoder vs cross-encoder; the funnel: retrieve top-N, rerank, keep top-k; LLM rerankers; latency and cost; thresholds; context assembly: dedupe, ordering, parent expansion, token budget)
Part D Generate and trust
 13 PROMPTING AND GROUNDING [CORE] (prompt templates; context formatting with source IDs; "answer only from the context"; citation formats; the "I don't know" path and thresholds; conflicting and outdated sources; verifying that claims are supported; quote and citation integrity; prompt injection hidden in retrieved documents: retrieved text is data, never instructions; position effects in long contexts)
 14 EVALUATION [CORE] (golden set design; retrieval metrics Hit@k, Recall@k, Precision@k, MRR, MAP, nDCG, each with a hand-worked example; generation metrics: faithfulness/groundedness, answer relevance, context precision and recall, citation accuracy, abstention accuracy; LLM-as-judge with rubrics, calibration against human labels and bias; error-analysis taxonomy: ingestion, chunking, retrieval miss, ranking, generation; ablations; confidence intervals on small test sets; regression tests and a CI gate; production feedback)
Part E Architecture patterns
 15 The seven patterns from Image 3, one page each (Native, Retrieve-and-rerank, Multimodal, Graph, Hybrid [vector+graph], Agentic/Router, Multi-agent), plus RAG vs GraphRAG vs Agentic RAG from Image 4 (built ahead of time vs decided at query time, best for, trade-offs, cost, latency), a pattern-selector page, and a short orientation page on further patterns (corrective, self-reflective, adaptive, contextual, temporal, SQL)
Part F Build it
 16 Project structure (Image 2): every file and folder explained, config.yaml design, secrets handling, logs, tests, entry point, API layer
 17 Reference implementation walkthrough (the real kit, file by file, with run commands, expected output and tests)
 18 Real-world projects (the five from Image 1) and the five outcomes turned into measurable acceptance tests
Part G Production and career
 19 RAG security and privacy (document poisoning, indirect prompt injection, tenant isolation, PII, audit logs, citation integrity, agent connector risks)
 20 Performance, cost and observability (per-stage latency budget, caching, batching, index tuning, traces and spans for retrieval, cost model)
 21 Debugging playbook (symptom -> likely cause -> test -> fix; flowchart: "right document not retrieved", "right document retrieved but wrong answer", "fabricated citation", "stale answer", "slow")
 22 Interview preparation (60+ technical Q&A with real answers, cheat sheets, glossary, references)
Tiers: the chapters carrying the CORE EIGHT (4, 7, 9, 10, 11, 12, 13, 14; dense retrieval is evidenced jointly by chapters 8 and 10) are Tier A+ (deepest). Chapters 2, 3, 5, 6, 8, 15, 16, 17, 19, 20, 21 are Tier A. Chapters 1, 18, 22 are Tier B. Orientation-only topics are Tier C. Show the tier badge on each chapter and never label Tier C as deep.

## 5. PAGE TEMPLATE AND TEACHING STANDARDS
Each page: title; one-line summary; reading time; "In 30 seconds" (2-4 takeaways); the explanation; diagram; worked example with real numbers; code (when relevant); lab (when relevant); "Watch out" (common mistakes); "Check yourself" (2-3 questions with reveal-to-see answers); links to the previous and next pages. Include only blocks that carry real content; no empty headings, no filler.
Teaching rules: beginner-first (define a term the first time it appears, give an analogy and say where it breaks); teach the concept, then the maths, then a worked example, THEN the lab; every lab says what it shows and what it does not represent. Every Tier A+ chapter has at least: a "why it exists" page, a "how it works" page with a worked numeric example, an "in code" page, a "lab" page, a "when it fails / debugging" page and an "experiment results" page showing measured numbers.
Minimum depth contract: Tier A+ chapter >= 4,500 words and >= 6 pages; Tier A chapter >= 3,000 words and >= 5 pages. Never pad to reach word counts.
Do not hand-write the HTML. Write each page as a source file with front-matter (id, title, chapter, tier, summary, takeaways, prerequisites, minutes, labs, code refs, quiz, references) and generate the HTML with build.py, which also builds the search index, outline, Implementation Matrix and coverage report.

## 6. NAVIGATION AND READER EXPERIENCE (MUST BE EASY)
Layout: top bar (breadcrumb Part > Chapter > Page, "Page 37 of N", search, theme, help); left outline tree (Part > Chapter > sub-topic pages, current page highlighted, per-page done ticks, per-chapter progress, collapsible); the centre page; on wide screens a right column holding the diagram or lab next to the text; a sticky bottom pager showing "Previous: <title>" and "Next: <title>" with the keyboard hints. A chapter landing page lists its sub-topics as cards (summary, minutes, status). The end of each page offers a "Next up" card.
Routing: hash routes such as #/c11/rrf-formula so links, the Back button and reload all work from file://. The total page count and every "n of N" come from the one real page list (never hard-coded).
Keyboard (implement exactly, and list in a "?" help overlay):
 Left / Right arrow = previous / next page.
 Shift+Left / Shift+Right = previous / next chapter.
 Home / End = first / last page of the chapter. ( [ and ] are also accepted for chapter prev/next.)
 Up / Down / Space / PageUp / PageDown keep native scrolling. Optional setting (off by default): "use Up/Down to change pages too". Settings also include (a) a switch to disable all single-key shortcuts (M, O, F, T, ?, /, [ and ]), required by WCAG 2.1.4, and (b) a switch to restore native Home/End scrolling, because Home/End as page navigation replaces native scroll-to-top/bottom.
 / or Ctrl/Cmd+K = search and jump palette. M = open the map. O = toggle outline. F = focus mode (hide side panels). T = toggle theme. ? = help. Esc closes any overlay.
 Safety rules: never act on arrow keys when focus is in input, textarea, select, contenteditable, a range slider, a tab list, the search palette or any open dialog, or when Ctrl/Cmd/Alt is held (so browser Back/Forward and text editing still work). Never trap focus. First page + Left, and last page + Right, do nothing visible except an accessible "start/end of handbook" message.
 After each page change: update the hash, scroll to top, move focus to the page heading (tabindex -1, no scroll jump), and announce "Page n of N: title" in an aria-live polite region. With prefers-reduced-motion, no slide animation; otherwise a subtle 150 ms directional fade or slide.
Touch: swipe left/right to move pages, disabled inside horizontally scrollable code, tables and labs; the Previous/Next buttons are always visible and at least 44 px.
Also: a Map view (the whole pipeline as a clickable diagram; click a stage to open its page), "Resume where you left off", reading-position memory, full-text search with highlighted matches across pages, glossary, quiz centre with flashcards, a print mode that renders all pages in order, and a settings panel (theme, arrow-key mode, reduced motion, text size).
Progress rules: progress changes only through learner actions (ticking "I understood this", passing a quiz, completing a lab task), never merely by visiting a page. Persist in localStorage (try/catch with in-memory fallback), export/import as JSON with a schema version, reject malformed imports with a clear message, and make Reset reliable: write state on every change (not on page unload) and use a reset marker so clearing and reloading cannot resurrect old progress.

## 7. DESIGN SYSTEM: "TEAL ATLAS" (deliberately NOT dark-navy-and-gold, NOT serif-luxury)
Feel: a bright, friendly, precise study atlas, like a clean engineering notebook meets a transit map. Colour-coded stages, soft cards, lots of clarity, zero clutter.
Tokens as CSS variables, light theme default (follow prefers-color-scheme; toggle persisted).
 Light "Daybreak": bg #F3F7F6, surface #FFFFFF, raised #E8F0EE, line #D3E0DD, ink #0E2A2F, muted #4B6469.
 Dark "Deep Sea": bg #061A1D, surface #0C2529, raised #12343A, line #1F4A51, ink #E6F4F2, muted #8FB0B3.
 Brand teal #0B7A75 (light) / #2DD4BF (dark); accent coral #C93F2B (text) / #FF7A66 (dark and fills). Verify and adjust every pair for WCAG AA.
 Stage colours are FILL and RAIL colours only. Never use them as text colour on light backgrounds (several fail 4.5:1; Chunk is about 2:1); use a darker shade of the same hue for text. Always pair them with an icon and a text label, never colour alone. Do not claim colour-blind safety: under simulated deuteranopia Filter/Rerank and Embed/Dense are nearly indistinguishable, so differentiate by icon and label: Load #5B6EE1, Chunk #F2A516, Embed #8A5CF5, Store/Index #1E9BE8, Query #E8498C, Dense #3A6FF0, Sparse #1FA971, Filter #7CB518, Hybrid/Fusion = brand teal, Rerank #F26B21, Grounding/Generate = coral, Evaluate #475569. The same colour means the same stage in every diagram, card, chip and lab.
Type: sans-forward system stacks only. Headings: ui-rounded, "Avenir Next", "Segoe UI Variable Display", "Segoe UI", Roboto, system-ui, sans-serif. Body: system-ui stack. Code: ui-monospace, "SF Mono", Consolas, monospace. Minimum body size 17px, line height 1.65, reading width about 70ch.
Shapes: 16px radius cards with a coloured left rail by stage, tinted pastel fills (as in the source images), subtle dotted-grid page background in light mode, "sticky-note" callouts for Tips and Watch-outs, flat vector diagrams with one consistent hand-built icon set drawn inline (document, scissors, vector, database, magnifier, funnel, shuffle, layers, shield-check, gauge, graph, robot). No gradients-everywhere, no glassmorphism, no gold, no serif display type.
Code panels: filename tab, language, line numbers, copy button, one status badge, large readable text, hand-written lightweight highlighter (Python, bash, YAML, JSON, SQL, Markdown, Dockerfile).
Diagrams are original, accurate, labelled, accessible (title/desc, static fallback), and zoomable.

## 8. IN-BROWSER LABS (vanilla JS; real algorithms; no libraries)
Each lab has a caption stating what it shows and what it does not, validated inputs (no NaN/Infinity), reset, keyboard operation, and a static fallback figure.
 L1 Chunk Lab: paste text; choose fixed / recursive / sentence / heading-aware; size and overlap; coloured chunks, overlap shaded, chunk-count formula, and a "split-fact detector" that warns when a marked key sentence is cut across a boundary.
 L2 Embedding lab: cosine, dot and L2 on user vectors with every arithmetic step shown, plus the normalised-equivalence demonstration.
 L3 Index lab: flat vs ANN on 2-D toy points (an IVF-style cluster-probing demo with an nprobe slider showing recall vs work). Badge SIMPLIFIED SIMULATION.
 L4 Metadata-filter lab: a small corpus with department, version, date, tenant; compare pre-filter vs post-filter with a limited ANN candidate pool, showing "fewer than k" and missed results; a tenant-leakage test that must show zero cross-tenant hits when the filter is applied at the store.
 L5 BM25 lab: tokenisation, IDF per term, term-frequency saturation, length normalisation, k1 and b sliders, a score table showing the formula with the numbers substituted.
 L6 Dense-vs-sparse lab: side-by-side results for preset queries (including "How do I reset my password?" and an exact error-code query).
 L7 Hybrid/RRF lab: two editable ranked lists, k, weights, the fused ranking with every term of the sum shown; a "scores on different scales" demonstration (0.95 vs 34.5) contrasting min-max normalisation with RRF.
 L8 Rerank lab: top-N before and after reranking, rank-change arrows, a top-k cut-off slider.
 L9 Grounding lab: paste answer and context; the tool validates citation markers against the supplied chunks, checks quoted spans appear verbatim, and flags sentences with weak lexical support. Label it a HEURISTIC, not an entailment model.
 L10 Evaluation lab: paste ranked results plus relevance labels, get Hit@k, Recall@k, Precision@k, MRR, MAP, nDCG; an ablation explorer showing the MEASURED results of the build; a CI-gate simulator.
 L11 Pattern selector (answers to 5 questions -> recommended pattern and why). L12 Pipeline stepper replaying one real, pre-computed trace of "How do I reset my password?" through all 9 steps. L13 Project-structure explorer (click a file or folder for its purpose, its code and its test). L14 Latency and cost budget calculator for a RAG request (all prices and timings are user-editable assumptions; embed no unverified prices). L15 Results ledger and README generator for the recipes (planned vs measured, method, environment, date, evidence; unfilled placeholders shown amber). L16 Graph and Agentic RAG lab: run the toy graph retriever and the plan-act-check loop on preset multi-hop and multi-source questions, showing entities, hops, tool calls, evidence and step count; badge SIMPLIFIED SIMULATION.
Dense retrieval in the browser: the build pre-computes REAL embeddings for the demo corpus and for the preset queries using the same local model as the kit, and stores them compactly. Free-text queries typed by the learner use BM25 plus a TOY hashed n-gram embedder that is badged "TOY: not a real embedding model". State clearly which results come from real vs toy vectors.

## 9. REFERENCE PROJECT (rag_project/) AND RECIPES
Reproduce Image 2's structure exactly, then add clearly marked extensions:
 rag_project/ README.md, requirements.txt (pinned and verified), .env.example (placeholders only), .gitignore (includes .env), config.yaml, main.py, logs/, tests/ (test_app.py as in Image 2, plus the extra test modules listed below)
 src/ingestion/{__init__,loader}.py (txt, md, html, csv, pdf, docx; a URL/website loader that is OFF by default and labelled REQUIRES NETWORK; metadata and ACL capture)
 src/chunking/{__init__,chunker}.py (fixed, recursive, sentence, heading-aware, parent-child; token-aware)
 src/embeddings/{__init__,embedder}.py (one interface; a local model; model name/version/dimension stored with the index)
 src/vectordb/{__init__,vector_store}.py (an interface with an exact NumPy backend for tests and FAISS (faiss-cpu) as the named ANN backend; optional adapters for ChromaDB, Pinecone (REQUIRES CREDENTIALS), Qdrant and pgvector; metadata pre-filtering)
 src/retrieval/{__init__,retriever}.py plus EXTENSIONS: dense.py, sparse.py (BM25 implemented from scratch), hybrid.py (RRF and weighted-normalised fusion), filters.py (a small filter language: eq, in, range, and/or; tenant and ACL enforced here in code), rerank.py (an interface with an optional real cross-encoder and a clearly named lexical stub)
 src/prompts/{__init__,prompt_templates}.py (versioned templates)
 src/grounding/ EXTENSION: citations.py (parse and validate [n] markers), verify.py (sentence-level support check), abstain.py (score-threshold and "insufficient context" path)
 src/llm/{__init__,llm_client}.py (a provider-agnostic client; a deterministic MOCK model by default so everything runs with no key; real providers (OpenAI, Claude/Anthropic, Gemini) selected only by environment variables)
 src/api/{__init__,routes}.py (FastAPI, with Flask named in the handbook as the alternative shown in Image 2: POST /ingest, POST /ask returning answer, citations, retrieved chunks with scores and which retriever produced them, a trace id; GET /health)
 src/utils/{__init__,helpers}.py (logging with secret redaction, config loading and validation, timing)
 src/evaluation/ EXTENSION: metrics.py, golden/*.jsonl, judge.py (optional LLM judge with a rubric plus a deterministic fallback), runner.py (ablation matrix and a markdown report), ci_gate.py
 src/patterns/ EXTENSION (SIMPLIFIED toy versions): graph_rag.py (rule-based entity extraction, adjacency-list graph, local neighbour expansion, simple community grouping) and agentic.py (plan-act-check loop with tool registry, evidence store, evaluator, optional memory and a hard step limit; runs on the mock LLM), each with tests
 .github/workflows/rag-eval.yml (runs tests and evals; fails below the thresholds in config.yaml)
Quick start in three commands (install, ingest, ask) in mock mode. Any first-run download (for example a tokenizer or model file) must be documented in the README, with an offline cache option and a clear error message.
Demo corpus: a fictional company ("Brightwater Co.") with 30-50 documents and a few hundred chunks: IT helpdesk (including "VPN error 809" and password reset), HR policy with 2024 and 2025 versions, API docs, release notes, security policy, finance expenses; mixed departments and two or three tenants; Markdown headings and tables; near-duplicates; conflicting versions; one document containing a hidden prompt-injection attempt.
Golden set (about 60 queries, each with expected source chunks and where relevant an expected answer): exact-identifier queries (about 10), paraphrase (about 12), multi-chunk (about 8), metadata-scoped (about 10), version/temporal (about 6), unanswerable (about 8, the system must abstain), tenant/ACL (about 6, zero leakage allowed), adversarial (about 4). Paraphrase queries must not reuse rare words from the target chunk; record a lexical-overlap score per query. The corpus and queries are synthetic and written by the builder, so results illustrate mechanisms and are not general benchmarks (say so in the handbook).
Tests (pytest) must include: chunker overlap arithmetic and no empty or oversized chunks; filter correctness and a tenant-leakage test that fails the build on any leak; BM25 against a hand-computed score; RRF against the worked example; hybrid union and de-duplication; reranker interface; citation validity and abstention on unanswerable queries; every metric against hand-computed values; API tests; config validation; secrets never appear in logs.
RECIPES (dist/recipes/), one per Image 1 project, each = config + sample data + golden mini-set + acceptance checks + README: Chat with PDFs; Company Knowledge Assistant (with access control); AI Research Paper Search (bundled sample abstracts, no network); Customer Support Bot; Handwritten Notes Q&A (OCR: REQUIRES LOCAL INSTALL of an OCR engine; supply a text-only fallback). Each recipe's "Done when" is measurable (for example: Hit@5 on its mini-set, zero tenant leakage, abstention accuracy).

## 10. MEASURED RESULTS AND EXPERIMENTS (NEVER FABRICATE)
The build must actually run the experiments and embed their raw outputs.
 Ablation arms: A dense only; B BM25 only; C hybrid with RRF; D hybrid with weighted normalised scores; E = C plus reranking; F = E plus metadata filter on scoped queries. Report Hit@k, Recall@k, MRR, nDCG@10 overall and per query category, plus per-stage latency p50 and p95.
 Chunking experiment: at least three chunk sizes crossed with at least two overlaps, compared on retrieval metrics.
 Generation metrics (faithfulness, citation accuracy, abstention accuracy): if no real LLM is available at build time, run with the MOCK model and label the table "MOCK LLM: validates the harness only, says nothing about real model quality", and mark real-model results NOT MEASURED. If a real model is used, record the provider, model, date and settings.
 Reranking: if only the lexical stub ran, label it and do NOT claim a reranking benefit; if a real cross-encoder ran, record its name and version.
 EMBEDDING MODEL AVAILABILITY: at the start of Phase 2, test whether a local neural embedding model can actually be obtained in this environment (network access may be restricted to package registries). If not, use a TF-IDF + truncated-SVD (LSA) embedder, label it "LOCAL LSA EMBEDDINGS: not a neural model", report neural-dense results as NOT MEASURED, and record the decision in DECISIONS.md.
 Always record: embedding model name/version/dimension, corpus size, number of queries, library versions, hardware, date, and report bootstrap 95% confidence intervals, plus a paired bootstrap on per-query differences for every arm-vs-arm comparison, with a plain-language warning about the small test set. Latency measured on a few-hundred-chunk corpus is not representative of production and must be labelled so. Report whatever the numbers show, including when hybrid or reranking does not help on this corpus, and explain why.
 Distinguish ILLUSTRATIVE numbers (hand-made teaching examples, including all numbers copied from the images) from MEASURED numbers visually and in text.

## 11. HONESTY, CODE BADGES AND REFERENCES
Every code block has exactly one badge from this list and the handbook shows a legend explaining it: RUNNABLE (executed by the build, environment known, dependencies installed, output checked, evidence recorded), RUNNABLE-LOCAL-UNVERIFIED, ILLUSTRATIVE, PSEUDOCODE, REQUIRES CREDENTIALS, REQUIRES CLOUD ACCOUNT, REQUIRES LOCAL INSTALL, REQUIRES GPU. Syntax checks alone never earn RUNNABLE. Show the evidence line (interpreter and version, exit code, date) next to each recorded output, and do not record brittle outputs (timings, file sizes, version-specific error wording) as exact expected text.
Never invent package APIs, versions, prices, benchmarks, model names or URLs. Pin dependency versions you have actually installed. Where unsure, add "verify against current docs: <official URL>".
References: official or primary sources only (library docs, original papers, vendor docs), linked to the rendered English page (not raw .md, raw.githubusercontent, .rst.txt source files or locale-specific pages unless no rendered page exists). Check each URL if the network is available, record the check date, and report any you could not check instead of implying they passed. Cite the primary source for RRF and for BM25 if you state their default constants (for example k = 60), and show a sensitivity check.
Acknowledgements page: credit the creator handles visible in the six source screenshots (Gen AI Tech Academy, softwaredeveloper077, MindBoost-Tutorix, AI automation / ai-automation.in, Learn With Sarvesh; the Image 6 graphic shows none) as inspiration, and draw every diagram originally.
Security stance: defences reduce risk and do not eliminate it. All attack examples are defensive and aimed only at the learner's own test system. Secrets only via environment variables; .env.example holds placeholders; teach provider spending limits.

## 12. DEFECTS SEEN IN EARLIER BUILDS: AVOID THEM
 No leftover scaffolding text in the final UI ("sample module", "SOON", "not written yet", "written chapters only") once content is complete.
 No leaked build-brief references in learner-facing text (for example "brief §2.1").
 Every counter ("Page n of N", chapter totals, progress) is computed from the real data, so no mismatches.
 Every status or code badge has a visible legend; do not add undefined badge names.
 No first-run network surprises in the kit without a documented offline path.
 Reset must really reset (see Section 6).
 Respect the size budget; lazy-parse large data blocks.
 Link hygiene as in Section 11.

## 13. VERIFICATION SUITE (RUN AFTER EVERY PHASE; REPORT REAL OUTPUT)
 1 HTML parses; no duplicate IDs; every internal link and hash route resolves; page count equals the outline count.
 2 `node --check` on extracted JS; a headless-browser test run (Playwright or similar) with zero console and page errors.
 3 NAVIGATION TESTS: Right/Left move exactly one page; start and end boundaries behave; Shift+arrows change chapter; Home/End work; arrows are ignored inside inputs, textareas, selects, range sliders, the search palette and open dialogs, and when Ctrl/Cmd/Alt is held; Back/Forward and deep links restore the page; focus lands on the page heading and the live region announces it; swipe works and is ignored in scrollable code and tables; the counter always equals the real list; the sidebar highlights the current page; progress persists across reload; Reset and malformed-import behaviour are correct.
 4 Zero external requests during load and after visiting every page (network log).
 5 No-JS check: all pages present in static markup and readable.
 6 SVG well-formed; diagrams have title/desc and a static fallback.
 7 Calculators and labs: unit tests with hand-computed expected values (BM25 worked example, RRF worked example, each retrieval metric, cosine vs L2 equivalence, overlap/chunk-count formula, filter results) plus fuzzing with empty, zero, negative, text and huge inputs (no NaN, Infinity or exceptions).
 8 Python: every RUNNABLE block executed; the kit installed from its pinned requirements in a clean virtualenv; full pytest run; ingest and ask run in mock mode; evaluation harness run and results written; the CI gate demonstrably fails on a deliberately broken change and passes on a good one.
 9 Accessibility: contrast in both themes, full keyboard operation, visible focus, labels on all controls, reduced-motion honoured, 360 px with no horizontal scroll, print stylesheet check.
 10 Placeholder scan (TODO, TBD, lorem, "coming soon"); only learner-facing code markers may remain.
 11 IMPLEMENTATION MATRIX (generated by build.py, fails the build if any cell is empty; each cell holds a concrete reference or an explicit status DONE / NOT MEASURED (reason) / NOT APPLICABLE (reason), never blank and never invented): rows = chunking, metadata filtering, dense retrieval, sparse retrieval, hybrid retrieval, reranking, grounding, evaluation; columns = teaching pages, worked example, lab, kit file, test names, measured result, debugging page, interview questions, status. Show it in the handbook as a page.
 12 COVERAGE MATRIX: every part of the six images (every item, every step, every pattern, every file in the project tree, every project and outcome) mapped to the page that teaches it, with word counts and tier; flag thin coverage and fix it before delivery.
 13 Performance: report HTML, JS, CSS and data sizes and initial-load time; lazy-parse large blocks.
If a check cannot run, mark it NOT RUN. Never imply it passed.

## 14. PHASES (ONE AT A TIME; VERIFY; UPDATE BUILD_STATE.md; REPORT IN <=10 LINES; STOP)
Any phase may be split into a/b sub-phases when it is too large for one session; the same verify-report-stop rules apply to each. Data dependencies run forward only: nothing may use a corpus, golden set, metric or trace that a later phase builds.
 Phase 1 SHELL: repo skeleton, design system, page template, build.py, the reader with ALL keyboard/touch/hash navigation, outline, search, themes, settings, progress system, diagram toolkit and icon set, the Implementation Matrix generator, navigation tests, and one complete sample chapter proving the whole pipeline.
 Phase 2 FOUNDATIONS AND DATA BACKBONE: chapters 1-2, the project-structure explorer, the pipeline-stepper shell (its real pre-computed trace is generated in Phase 4), the kit skeleton with config, loader and the mock LLM, AND the demo corpus, the golden set, evaluation/metrics.py with hand-computed tests, a runner.py skeleton, and the embedding-model availability check (Section 10).
 Phase 3 INDEX (suggested split: 3a chapters 3, 5, 6 with labs L2, L3; 3b chapters 4, 7 with labs L1, L4, tests and the chunking experiment): chapters 3-7, kit modules, tests.
 Phase 4 RETRIEVAL (suggested split: 4a chapters 8-10 with labs L5, L6; 4b chapters 11-12 with labs L7, L8, the ablation experiments and the real pipeline trace for the stepper): kit modules (dense, BM25, filters, RRF, rerank) and tests.
 Phase 5 TRUST: chapters 13-14 with labs L9-L10, the grounding modules, the full evaluation harness (building on Phase 2's metrics and golden set), judge.py, measured generation results and the CI gate.
 Phase 6 PATTERNS AND PROJECTS: chapters 15-18, the pattern selector, the toy graph and agentic modules with tests, lab L16, the five recipes and acceptance checks.
 Phase 7 PRODUCTION AND CAREER: chapters 19-22, the interview bank (60+), glossary, cheat sheets, references, the cost-budget calculator and the ledger/README generator.
 Phase 8 AUDIT AND POLISH: both matrices, the full verification suite, accessibility, print, performance, the zip, and the final report.
If the budget runs short, protect in this order: CORE EIGHT chapters and the kit, then verification and measured results, then navigation quality, then patterns, then recipes, then the rest. Never ship a chapter shell with empty sections: cut scope and record it in BUILD_STATE.md.

## 15. FINAL REPORT (MEASURED FACTS ONLY)
File names and sizes; page, chapter and tier counts; lab, diagram and quiz counts; interview Q&A count; the Implementation Matrix and Coverage Matrix results; kit file and test counts with real pass/fail output; the measured ablation and chunking results with environment details; the checks marked NOT RUN; known limitations; scope cuts and why; how to open and use the handbook, keyboard shortcuts, and how to run the kit.

## 16. SUCCESS STANDARD
A learner can read the pages in order with the arrow keys, understand every stage of a RAG system, run the working project with no API key, switch components on and off (dense, BM25, hybrid, filters, reranking, grounding), see measured evidence of what each one changes, break and debug it on purpose, and explain every design choice in an interview. Quality over quantity; evidence over claims.