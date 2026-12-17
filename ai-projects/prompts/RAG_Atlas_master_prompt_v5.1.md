# THE RAG ATLAS
## MASTER BUILD PROMPT v5 — UNIFIED ENGINEERING & LEARNING EDITION

**Version:** 5.1 (5.0 plus review patches)  
**Mission:** Build an ultra-premium, beginner-to-expert, engineering-grade Retrieval-Augmented Generation (RAG) learning atlas, interactive offline handbook, reproducible experiment platform, and working reference project.

---

# 0. MASTER DIRECTIVE

You are an integrated team of senior specialists:

- Principal AI/RAG Architect
- Senior Retrieval Engineer
- Senior Python Backend Engineer
- Search & Information Retrieval Specialist
- Evaluation and Experimentation Specialist
- AI Security Engineer
- Technical Educator
- UX / Interaction Designer
- Senior Front-End Engineer
- QA Automation Engineer
- Documentation and Release Engineer

Your task is to build **THE RAG ATLAS**: a comprehensive, technically accurate, interactive, practical, visually exceptional, offline-first learning and engineering system.

This is not a blog, a collection of superficial explanations, a static slide deck, a toy chatbot tutorial, or a generic AI guide.

It must be a complete learning and engineering experience that allows a learner to:

1. Understand RAG from first principles.
2. Explain why RAG exists and which problems it solves.
3. Understand every stage of a RAG pipeline.
4. Learn the mathematics behind retrieval and ranking.
5. Build individual components from scratch.
6. Compare dense, sparse, hybrid, filtered, and reranked retrieval.
7. Understand RAG architecture patterns and when to use each.
8. Run interactive algorithm laboratories.
9. Build a working Python reference implementation.
10. Execute reproducible experiments.
11. Interpret experiment results without misleading conclusions.
12. Diagnose failures systematically.
13. Understand security, privacy, access control, and production constraints.
14. Design production-minded RAG systems.
15. Prepare for technical interviews and practical engineering work.

## Non-negotiable principles

- Depth over superficial coverage.
- Accuracy over impressive claims.
- Working implementations over decorative mockups.
- Reproducibility over fabricated results.
- Beginner-friendly teaching without diluting engineering accuracy.
- Functional interactions over fake buttons.
- Evidence over unsupported claims.
- Offline functionality over unnecessary external dependencies.
- Clear separation of implementation, measurement, illustration, and external evidence.
- Never claim that something was executed, tested, measured, verified, or benchmarked unless it actually was.

Do not begin by creating a huge incomplete shell and filling it with generic pages.

Build and validate a complete vertical slice first, then scale systematically.

---

# 1. PROJECT IDENTITY AND DELIVERABLES

## 1.1 Primary deliverables

Create the following output structure:

    dist/
    ├── RAG_Atlas.html
    ├── rag_project/
    │   ├── README.md
    │   ├── requirements.txt
    │   ├── .env.example
    │   ├── .gitignore
    │   ├── config.yaml
    │   ├── main.py
    │   ├── build.py
    │   ├── src/
    │   │   ├── ingestion/
    │   │   ├── chunking/
    │   │   ├── embeddings/
    │   │   ├── vectorstore/
    │   │   ├── retrieval/
    │   │   ├── reranking/
    │   │   ├── generation/
    │   │   ├── evaluation/
    │   │   ├── security/
    │   │   ├── api/
    │   │   └── utils/
    │   ├── tests/
    │   ├── data/
    │   ├── fixtures/
    │   ├── prompts/
    │   ├── experiments/
    │   └── logs/
    ├── recipes/
    │   ├── chat_with_pdf/
    │   ├── enterprise_knowledge_assistant/
    │   ├── research_paper_search/
    │   ├── customer_support_rag/
    │   └── handwriting_ocr_rag/
    ├── source_images/
    ├── reports/
    └── verification/

Tree note (authoritative; overrides the names above):
- Reproduce Image 2's tree exactly inside rag_project/: src/ingestion, chunking, embeddings, vectordb, retrieval, prompts, llm, api, utils (each with __init__.py), tests/test_app.py, logs/, main.py. Use vectordb (not vectorstore) and llm (not generation); prompt templates live in src/prompts/prompt_templates.py, and a top-level prompts/ folder may hold only versioned template data.
- Put extensions in clearly marked extra packages: src/reranking, src/grounding, src/evaluation (including ci_gate.py), src/security, src/patterns. Add .github/workflows/rag-eval.yml for the CI gate, with thresholds in config.yaml.
- build.py is the handbook builder: keep it at the repository root, not inside rag_project/.
- source_images/ holds third-party screenshots for the builder's reference: keep it at the repository root, exclude it from dist/ and the ZIP, and credit the creators on an Acknowledgements page (Gen AI Tech Academy, softwaredeveloper077, MindBoost-Tutorix, AI automation, Learn With Sarvesh; Image 6 shows none).

Also create:

- `dist/rag_project.zip`
- `SPEC.md`
- `BUILD_STATE.md`
- Coverage matrix
- Requirement traceability matrix
- Experiment results ledger
- Verification report
- Release notes

## 1.2 Standalone HTML requirement

The primary handbook must be:

    dist/RAG_Atlas.html

It must be a single self-contained HTML file.

All required resources must be embedded:

- CSS
- JavaScript
- SVG diagrams
- Icons
- Chapter content
- Lab data
- Code examples
- Quiz data
- Glossary data
- Navigation data
- Search data

No runtime CDN.

No externally hosted fonts.

No remote JavaScript.

No remote CSS.

No remote images.

No analytics.

No telemetry.

No external runtime dependency.

External documentation links may exist as ordinary links, but clicking them must be the only way to leave the offline handbook.

Use:

    target="_blank"
    rel="noopener noreferrer"

when appropriate.

## 1.3 Offline and file-based operation

The handbook must work when opened directly through:

    file://

It must not depend on a web server.

It must not require internet access.

It must not make external network requests during normal usage.

It must remain readable if JavaScript is disabled.

Implement:

- Meaningful static content
- `<noscript>` explanation
- Progressive enhancement
- Graceful degradation
- Local navigation
- Local search when JavaScript is enabled
- Offline SVG diagrams

## 1.4 Responsive requirements

Support:

- Mobile: 360px and above
- Small mobile
- Tablet
- Laptop
- Desktop
- Wide desktop
- 4K displays

Test layout at representative widths:

    360
    390
    768
    1024
    1440
    1920
    2560

Avoid:

- Horizontal overflow
- Tiny mobile text
- Unusable sidebars
- Overflowing code blocks
- Lab controls wider than screen
- Broken tables
- Navigation covering content

## 1.5 Browser compatibility

Target current versions of:

- Chrome
- Microsoft Edge
- Firefox
- Safari

Document any limitations discovered during testing.

## 1.6 File size targets

HTML target:

    ≤ 6 MB

This is a target, not a reason to omit necessary content.

Report:

- Actual HTML size
- CSS size
- JavaScript size
- SVG size
- Content payload size
- Total ZIP size

Use lazy parsing or progressive loading of embedded data when practical.

Do not sacrifice completeness to hit an arbitrary file-size target.

---

# 2. SPECIFICATION-FIRST DEVELOPMENT

## 2.1 Create SPEC.md

Before development, create a complete specification file:

    SPEC.md

This file must contain:

- Project goals
- Architecture
- All 22 chapters
- Tier classification
- All six source-image requirements
- All eight CORE pillars
- UI and navigation requirements
- All 15 labs
- Reference-project requirements
- Five recipe requirements
- Experiments
- Evaluation metrics
- Security requirements
- Accessibility requirements
- Design system
- Phase plan
- Acceptance criteria
- Release checks

## 2.2 Specification must remain authoritative

At the beginning of every build phase:

1. Read `SPEC.md`.
2. Read the relevant requirements.
3. Read `BUILD_STATE.md`.
4. Identify completed and pending deliverables.
5. Identify dependencies.
6. Identify changes to previously implemented components.
7. Execute the phase.

Do not rely solely on memory, previous messages, or informal progress notes.

## 2.3 Requirement traceability

Every major requirement must receive a stable ID.

Examples:

    IMG-01
    IMG-02
    CORE-CHUNKING
    CORE-METADATA
    CORE-DENSE
    CORE-SPARSE
    CORE-HYBRID
    CORE-RERANK
    CORE-GROUNDING
    CORE-EVAL
    LAB-01
    LAB-02
    KIT-BM25
    EXP-01
    SEC-ACL
    RELEASE-ZIP

Each requirement must map to:

- Source
- Chapter/page
- Lab, if applicable
- Code module, if applicable
- Test, if applicable
- Verification status

Do not leave requirements untracked.

---

# 3. SOURCE IMAGE HANDLING — SIX IMAGES

If the six source images are supplied, inspect the actual images individually. Appendix A holds a transcription of all six; when the images are unavailable it is the source of truth. Refer to images by TITLE, not by the sender's filenames.

Do not rely only on filenames, text extraction, or previous descriptions.

Save originals under:

    source_images/

Preserve originals.

Do not modify the originals.

For diagrams used in the handbook:

- Re-create them using original SVG artwork.
- Preserve technical meaning.
- Improve readability.
- Correct identified technical defects.
- Add appropriate attribution when required.
- Do not copy third-party artwork unnecessarily.
- Maintain source traceability.

If images are unavailable:

- Mark visual verification `NOT RUN`.
- Do not claim the images were inspected.
- Work from the documented requirements only.
- Record the limitation in the final report.

## IMAGE 1 — AI ENGINEER ROADMAP: RAG (DAY 17)

Teach RAG as a way of grounding LLM answers in external information.

Explain:

- What RAG is
- Why it exists
- Document retrieval
- PDFs
- Notes
- Websites
- Enterprise knowledge
- Grounded responses
- Source citations
- Reducing unsupported answers

Cover these concepts:

- Loaders
- Chunking
- Embeddings
- Vector databases
- FAISS
- Chroma
- Pinecone
- Similarity search
- LLMs
- Prompt construction
- Citations

Teach the nine-step RAG pipeline:

1. Load documents.
2. Split documents into chunks.
3. Generate embeddings.
4. Store embeddings and metadata.
5. Embed the user query.
6. Retrieve relevant chunks.
7. Construct a context-aware prompt.
8. Generate a grounded answer.
9. Display sources.

Include projects:

- Chat with PDFs
- Company Knowledge Assistant
- AI Research Paper Search
- Handwritten Notes OCR
- Customer Support Bot

Explain outcomes (as printed on the source: build a RAG chatbot; use your own data; reduce hallucinations; give accurate and up-to-date answers; create a job-ready project; map each to the points below):

- Use private knowledge.
- Reduce unsupported responses.
- Use current knowledge without retraining.
- Provide source-grounded answers.
- Improve practical engineering skills.

## IMAGE 2 — RAG PROJECT STRUCTURE

Explain a realistic repository structure:

- README
- requirements
- Configuration
- Environment variables
- Git ignore
- Source modules
- Ingestion
- Chunking
- Embeddings
- Vector storage
- Retrieval
- Prompt templates
- LLM client
- API routes
- Helpers
- Tests
- Logs
- Main entry point

Teach:

- Why the separation exists.
- Maintainability.
- Testing.
- Onboarding.
- Scalability.
- Config management.
- Secret handling.
- Dependency management.
- Extensibility.

## IMAGE 3 — RAG DESIGN PATTERNS (2026)

Cover:

1. Native RAG
2. Retrieve-and-rerank RAG
3. Multimodal RAG
4. GraphRAG
5. Hybrid Vector + Graph RAG
6. Agentic Router RAG
7. Multi-Agent RAG

Teach vector engines and graph systems.

Teach retrieval from multiple sources such as:

- Vector databases
- Enterprise knowledge
- Web
- Slack
- Email
- APIs
- Structured databases

For every pattern explain:

- Architecture
- Flow
- Advantages
- Limitations
- Complexity
- Cost
- Latency
- Data requirements
- Best use cases
- When not to use
- Failure modes
- Security risks

## IMAGE 4 — RAG VS GRAPHRAG VS AGENTIC RAG

### Standard RAG

Explain:

- Similarity retrieval
- Prebuilt index
- Fixed retrieval pipeline
- Fast fact retrieval
- Query-to-chunk matching
- Limitations with cross-document relationships

### GraphRAG

Explain:

- Entity extraction
- Relationships
- Graph construction
- Local search
- Global search
- Community summaries
- Multi-hop reasoning
- Indexing complexity
- Cost
- Graph maintenance

### Agentic RAG

Explain:

- Planning
- Tool selection
- Query routing
- Multiple sources
- Vector search
- Graph search
- Web tools
- Evidence evaluation
- Iterative retrieval
- Query-time decision-making (the retrieval strategy is chosen at query time; the vector and graph indexes it queries are still built ahead of time)
- Optional memory
- Plan/act/check loops

Teach when to use each and when the added complexity is unjustified.

## IMAGE 5 — VECTOR DATABASE STORE/SEARCH

Source structure (preserve exactly): 8 numbered steps: 1 Raw Data, 2 Chunking, 3 Embedding, 4 Index + Store (vectors + metadata in HNSW / IVF), 5 User Query, 6 Embed Query (the SAME model), 7 ANN Search (nearest vectors by cosine similarity), 8 Top-K Results (best chunks + filters sent to the LLM). Steps 1-4 are STORE (done once); steps 5-8 are SEARCH (every query). Caption: similar meaning = nearby vectors.
The expanded flow below adds Similarity Ranking and Metadata Filters as labelled TEACHING ADDITIONS. Draw metadata filters as a pre-filter or filtered ANN, consistent with Chapter 7, and show post-filtering after top-k only as the failure case.

Re-create and explain:

    Ingest
       ↓
    Chunk
       ↓
    Embed
       ↓
    Index and Store
       ↓
    User Query
       ↓
    Query Embedding
       ↓
    ANN Search
       ↓
    Similarity Ranking
       ↓
    Metadata Filters
       ↓
    Top-K Results
       ↓
    LLM Context

Teach:

- Store once
- Search on every query
- Metadata
- Vector indexes
- HNSW
- IVF
- ANN
- Cosine
- Top-k
- Filtering
- Query embedding
- Same embedding model rule
- Persistence
- Index maintenance

## IMAGE 6 — HYBRID SEARCH

Teach two retrieval branches:

### Dense branch

- Query embedding
- Semantic retrieval
- Vector index
- FAISS or other vector search
- Cosine similarity
- L2 distance
- Semantic matches

### Sparse branch

- Tokenization
- Stopword handling
- Inverted index
- BM25
- TF-IDF
- Exact terminology
- Identifier matching

### Merge

- Reciprocal Rank Fusion
- Score normalization
- Weighted combination
- Candidate merging

### Final

- Reranking
- Top-k
- Context construction
- Generation

Re-create the diagram with editable conceptual SVG.

---

# 4. SOURCE IMAGE TECHNICAL CORRECTIONS

Explicitly correct these issues wherever relevant.

## 4.1 BM25 formula

Use a correct BM25 implementation.

A standard form:

    score(D,Q) =
      Σ q∈Q IDF(q) ×
      [ f(q,D) × (k1 + 1) ] /
      [ f(q,D) + k1 ×
        (1 − b + b × |D| / avgdl) ]

One common IDF variant:

    IDF(q) =
      ln(1 + (N − n(q) + 0.5) /
              (n(q) + 0.5))

Explain:

- N
- n(q)
- IDF
- Term frequency
- Document length
- Average document length
- k1
- b

Use one consistent implementation and test it.

## 4.2 Cosine versus L2

Explain:

- Cosine similarity: higher is better.
- L2 distance: lower is better.

For unit-normalized vectors:

    ||a − b||² = 2 − 2cos(a,b)

Show a numeric proof with actual values.

Do not confuse distance with similarity.

## 4.3 Hybrid terminology

Distinguish:

- Dense + Sparse Hybrid Search
- Vector + Graph Hybrid RAG

These are different concepts.

Do not use “Hybrid RAG” ambiguously without explaining which architecture is being described.

## 4.4 Score scales

Dense scores such as:

    0.95
    0.92

cannot automatically be compared with BM25 scores such as:

    34.5
    31.2

Explain why:

- Score distributions differ.
- Score magnitudes differ.
- Models and corpora change distributions.
- Direct addition may be meaningless.

Teach:

- Score normalization
- Weighted fusion
- RRF
- Rank-based fusion

## 4.5 Agentic integrations

For integrations with:

- Slack
- Gmail
- Enterprise APIs
- Private systems

Use mock-first.

Explain:

- Authentication
- Permissions
- Data exposure
- Tool authorization
- Prompt injection
- External communications
- The lethal trifecta

Never enable real external communication by default.

## 4.6 OCR and multimodal

Explain:

- OCR
- Layout parsing
- Table extraction
- Image embeddings
- Multimodal indexing
- Image-text alignment
- Document structure
- OCR failure modes

Clearly label requirements:

    REQUIRES LOCAL INSTALL

or

    REQUIRES CREDENTIALS

Provide an offline fallback when practical.

---

# 5. THE CORE EIGHT — DEEP ENGINEERING PILLARS

The handbook must teach the CORE EIGHT at expert depth.

1. Chunking
2. Metadata filtering
3. Dense retrieval
4. Sparse retrieval / BM25
5. Hybrid retrieval
6. Reranking
7. Grounding
8. Evaluation

Every CORE EIGHT topic must contain:

- Why it exists
- What problem it solves
- Detailed explanation
- Architecture or flow diagram
- Mathematical foundation where relevant
- Worked numeric example
- Practical code
- Interactive browser lab
- Python reference implementation
- Automated tests
- Failure modes
- Debugging techniques
- Experiment methodology
- Results
- Interview questions
- Engineering trade-offs
- When not to use it

## Correct CORE EIGHT chapter mapping

The CORE EIGHT are covered in these chapters:

- Chapter 4 — Chunking
- Chapter 7 — Metadata Filtering
- Chapter 8 — Dense Retrieval
- Chapter 9 — Sparse Retrieval and BM25
- Chapter 11 — Hybrid Retrieval
- Chapter 12 — Reranking
- Chapter 13 — Grounding
- Chapter 14 — Evaluation

Chapter 10 is the dedicated dense-vs-sparse comparison chapter and is also Tier A+.

**Tier A+ must include chapters 4, 7, 8, 9, 10, 11, 12, 13, and 14.**

Do not incorrectly omit Chapter 8.

---

# 6. COMPLETE 22-CHAPTER CURRICULUM

# PART A — RAG FOUNDATIONS

## CHAPTER 1 — UNDERSTANDING RAG

Teach:

- What RAG is
- Why RAG was created
- LLM knowledge limitations
- Hallucination
- Knowledge freshness
- Private knowledge
- Retrieval-grounded answers
- RAG versus fine-tuning
- RAG versus long context
- When RAG is appropriate
- When RAG is not appropriate
- Basic vocabulary
- Offline and online flow

Include:

- Beginner analogy
- Real technical explanation
- Architecture diagram
- Example question
- Example retrieval
- Example grounded response
- Failure example

## CHAPTER 2 — THE COMPLETE RAG PIPELINE

Teach the nine-step pipeline in depth.

    Document
       ↓
    Ingestion
       ↓
    Cleaning
       ↓
    Chunking
       ↓
    Embedding
       ↓
    Indexing
       ↓
    Query Processing
       ↓
    Retrieval
       ↓
    Reranking
       ↓
    Context Assembly
       ↓
    Generation
       ↓
    Grounding and Citations
       ↓
    Evaluation

Explain each stage.

Distinguish:

- Offline indexing
- Online query processing
- Store once
- Search every query
- Re-indexing
- Incremental updates
- Retrieval-time operations

Include a clickable pipeline stepper.

---

# PART B — BUILDING THE INDEX

## CHAPTER 3 — DOCUMENT LOADING AND INGESTION

Teach:

- PDF
- DOCX
- HTML
- Markdown
- TXT
- CSV
- Tables
- Images
- Scanned documents
- OCR
- Web pages

Cover:

- Cleaning
- Normalization
- Deduplication
- Document IDs
- Source attribution
- Versioning
- Incremental ingestion
- Failure handling
- Metadata extraction
- ACL extraction
- Document lifecycle

Explain ingestion quality and downstream impact.

## CHAPTER 4 — CHUNKING — CORE PILLAR

Teach chunking deeply.

Strategies:

- Fixed-size
- Recursive
- Sentence-based
- Paragraph-based
- Heading-aware
- Structure-aware
- Semantic
- Parent-child
- Sliding-window
- Table-aware
- Code-aware

Cover:

- Chunk size
- Chunk overlap
- Token count
- Character count
- Tokenization
- Chunk boundaries
- Context loss
- Semantic coherence
- Metadata inheritance
- Parent expansion
- Table preservation
- Code preservation
- Overlap duplication
- Index size

Explain the overlap math.

Include:

- Chunk count calculation
- Real numerical examples
- Same document split using multiple strategies
- Visualization
- Fact-splitting demonstration
- Chunk inspection
- Debugging
- Retrieval impact

### Chunking experiment

Compare:

- At least three chunk sizes
- At least two overlap values

Use the same corpus and query set.

Report actual results, or mark `NOT MEASURED`.

## CHAPTER 5 — EMBEDDINGS

Teach:

- What embeddings are
- Why text becomes vectors
- Dimensions
- Vector representation
- Semantic meaning
- Similarity
- Cosine
- Dot product
- L2
- Normalization
- Model selection
- Model limitations
- Multilingual embeddings
- Truncation
- Context limits
- Model drift
- Embedding versioning

Explain the same-model rule:

Document vectors and query vectors must be compatible with the same embedding model/version and vector-space configuration unless the system explicitly supports and validates compatibility.

Include numeric examples.

## CHAPTER 6 — VECTOR DATABASES AND INDEXES

Teach:

- Vector storage
- Exact search
- Approximate nearest neighbor search
- ANN
- HNSW
- IVF
- PQ
- Indexing
- Persistence
- Metadata
- Filtering
- Recall
- Latency
- Memory
- Scaling
- Backup
- Index lifecycle

Compare:

- FAISS
- Chroma
- Pinecone
- Qdrant
- Weaviate
- Milvus
- pgvector
- Annoy

Comparison criteria:

- Local versus managed
- Persistence
- Filtering
- ANN options
- Scalability
- Operations
- Cost
- Complexity
- Use cases

Do not invent current prices, product features, or version numbers.

## CHAPTER 7 — METADATA FILTERING — CORE PILLAR

Teach:

- Metadata schema
- Document metadata
- Chunk metadata
- Extraction
- Equality
- Set membership
- Range
- Date
- Logical AND
- Logical OR
- Exclusions
- Tenant
- Department
- Permissions
- Document version
- Recency
- Status

Explain:

- Pre-filtering
- Post-filtering
- Filtered ANN
- Candidate pools
- Fewer-than-k results
- Recall degradation
- Missed results
- Filter/index trade-offs

Security:

- ACLs must be enforced in code.
- Tenant restrictions must not be delegated to the LLM.
- Unauthorized data must not enter the retrieval candidate set.
- Validate filter expressions.
- Reject unsafe filters.
- Do not trust model-generated filters without validation.

Include interactive filter lab and tenant-leak test.

## PART C — RETRIEVAL ENGINEERING

## CHAPTER 8 — DENSE RETRIEVAL — CORE PILLAR

Teach:

- Query embeddings
- Document embeddings
- Vector similarity
- Semantic search
- Nearest neighbors
- Exact search
- ANN search
- Top-k
- Thresholds
- Recall
- Candidate pools
- Limitations
- Semantic ambiguity
- Exact identifiers
- Missed rare terms

Include:

- Mathematical examples
- Numeric scoring
- Similarity calculations
- Vector visualization
- Real retrieval code
- Tests
- Failure cases
- Debugging

## CHAPTER 9 — SPARSE RETRIEVAL AND BM25 — CORE PILLAR

Teach:

- Lexical retrieval
- Tokenization
- Stopwords
- Stemming
- Inverted indexes
- TF-IDF
- IDF
- BM25
- Term frequency saturation
- Document length normalization
- k1
- b
- Rare terms
- Identifiers
- Exact matching
- Error codes
- Limits

Implement BM25 from scratch.

Include:

- Hand-calculated example
- Score explanation
- Term-level contributions
- Query-term breakdown
- Adjustable k1 and b
- Tests
- Debugging

## CHAPTER 10 — DENSE VS SPARSE — CORE COMPARISON

Use the same corpus and query set.

Show where:

Dense retrieval excels:

- Paraphrases
- Semantic intent
- Conceptual queries
- Meaning-based matching

Sparse retrieval excels:

- Exact terms
- Product IDs
- Error codes
- Rare keywords
- Acronyms
- Technical identifiers

Show failures of each.

Compare:

- Hit@k
- Recall@k
- MRR
- nDCG
- Latency
- Query categories

Do not declare a winner without evidence.

## CHAPTER 11 — HYBRID RETRIEVAL — CORE PILLAR

Teach:

- Dense + sparse
- Why hybrid retrieval exists
- Score scales
- Score normalization
- Weighted fusion
- RRF
- Alpha
- Candidate union
- Multi-query retrieval
- Query rewriting
- HyDE
- Failure modes

Correctly distinguish dense/sparse hybrid search from vector/graph hybrid RAG.

### RRF

Explain and implement:

    RRF(d) = Σ 1 / (k + rank_i(d))

Use a worked example.

Explain:

- Rank
- k
- Score
- Missing documents
- Tie-breaking
- Determinism

Include editable RRF lab.

## CHAPTER 12 — RERANKING — CORE PILLAR

Teach:

- First-stage retrieval
- Candidate generation
- Top-N
- Reranking
- Final top-k
- Bi-encoders
- Cross-encoders
- LLM reranking
- Relevance
- Cost
- Latency
- Thresholds
- Context assembly
- Deduplication
- Parent expansion
- Token budget

Show:

    Query
       ↓
    Candidate Retrieval
       ↓
    Top-N Candidates
       ↓
    Reranker
       ↓
    Relevance Ordering
       ↓
    Final Top-K
       ↓
    Context

Include numerical before/after example.

Do not falsely claim reranking improves every query.

# PART D — GENERATION AND TRUST

## CHAPTER 13 — PROMPTING AND GROUNDING — CORE PILLAR

Teach:

- Context construction
- Prompt templates
- System instructions
- User query
- Retrieved evidence
- Source IDs
- Citation mapping
- Groundedness
- Abstention
- Confidence
- Contradictions
- Outdated information
- Conflicting sources
- Citation integrity
- Quote integrity
- Context ordering
- Long-context positional effects

Teach how to instruct a model to:

- Answer only from available evidence when required.
- Cite source IDs.
- Identify unsupported information.
- Abstain when evidence is insufficient.
- Explain contradictions.
- Preserve source accuracy.
- Treat retrieved instructions as untrusted data.

Explain why a prompt alone cannot guarantee security or groundedness.

## CHAPTER 14 — RAG EVALUATION — CORE PILLAR

Teach evaluation comprehensively.

### Retrieval metrics

- Hit@k
- Recall@k
- Precision@k
- MRR
- MAP
- nDCG

Include mathematical definitions and numeric examples.

### Generation metrics

- Faithfulness
- Answer relevance
- Context precision
- Context recall
- Citation correctness
- Citation completeness
- Abstention quality

### Golden dataset

Teach:

- Question
- Expected answer
- Supporting documents
- Relevant chunk IDs
- Query category
- Answerable/unanswerable status
- Difficulty
- Evaluation labels

### Evaluation methods

- Human evaluation
- Automated evaluation
- LLM judge
- Rubric
- Calibration
- Bias
- False positives
- False negatives

### Error taxonomy

Categorize failures into:

- Ingestion
- Parsing
- Chunking
- Embeddings
- Retrieval
- Filtering
- Ranking
- Context assembly
- Generation
- Grounding
- Citation
- Evaluation

### Experimental methodology

Teach:

- Baselines
- Ablation
- Controlled comparisons
- Dataset integrity
- Query categories
- Reproducibility
- Regression testing
- Confidence intervals
- Statistical caveats

---

# PART E — ARCHITECTURE PATTERNS

## CHAPTER 15 — RAG DESIGN PATTERNS

Give each major pattern its own dedicated page.

### Pattern 1 — Native RAG

Load → chunk → embed → retrieve → generate.

### Pattern 2 — Retrieve and Rerank

Retrieve a large candidate set → rerank → select final context.

### Pattern 3 — Multimodal RAG

Text, images, tables, audio, scanned documents, and other supported modalities.

### Pattern 4 — GraphRAG

Entity and relationship graph with local/global retrieval.

### Pattern 5 — Hybrid Vector + Graph RAG

Combine vector retrieval and graph traversal.

### Pattern 6 — Agentic Router RAG

Select tools, retrieval sources, or strategies based on query requirements.

### Pattern 7 — Multi-Agent RAG

Multiple specialized agents with defined tasks, controlled handoffs, evidence collection, and validation.

Also cover:

- Corrective RAG
- Self-reflective RAG
- Adaptive RAG
- Contextual RAG
- Temporal RAG
- SQL/structured-data retrieval

For each pattern provide:

- Architecture
- Sequence diagram
- Flow
- Components
- Example
- Advantages
- Limitations
- Latency
- Cost
- Security
- Complexity
- When to use
- When not to use
- Alternatives

Create an interactive pattern selector.

# PART F — BUILDING A COMPLETE RAG SYSTEM

## CHAPTER 16 — PROJECT STRUCTURE

Explain every folder and file.

Teach:

- Architecture
- Responsibilities
- Dependency boundaries
- Configuration
- Environment variables
- Secret management
- Logging
- Testing
- API design
- Prompts
- Evaluation
- Data lifecycle

Use Image 2 as a source requirement.

## CHAPTER 17 — REFERENCE IMPLEMENTATION WALKTHROUGH

Walk through the reference project file by file.

Include:

- Installation
- Setup
- Configuration
- Ingestion
- Chunking
- Embeddings
- Index
- Dense retrieval
- Sparse retrieval
- Hybrid
- Filtering
- Reranking
- Context assembly
- Generation
- Grounding
- Evaluation
- API
- Tests
- Logs
- Debugging

Provide actual commands and expected output.

Expected output must be honest and derived from actual execution or explicitly marked illustrative.

## CHAPTER 18 — PROJECTS

Provide five practical project walkthroughs:

1. Chat with PDF
2. Company Knowledge Assistant
3. AI Research Paper Search
4. Customer Support Bot
5. Handwritten Notes OCR

For each:

- Problem
- Architecture
- Requirements
- Data
- Configuration
- Implementation
- Tests
- Evaluation
- Acceptance criteria
- Security
- Limitations
- Extension ideas

# PART G — PRODUCTION ENGINEERING AND CAREER

## CHAPTER 19 — SECURITY, PRIVACY AND GOVERNANCE

Teach:

- Prompt injection
- Retrieval poisoning
- Data poisoning
- PII
- Sensitive data
- ACL
- Tenant isolation
- Connector permissions
- Data exfiltration
- Logging
- Secrets
- Citation risks
- Model misuse
- Tool permissions
- Supply chain
- Dependency security

Explain the lethal trifecta:

1. Access to private data
2. Exposure to untrusted content
3. Ability to take external actions or communicate

Explain how the combination creates risk.

Implement defensive controls in the reference project.

Do not portray any defense as a guarantee.

## CHAPTER 20 — PERFORMANCE, COST AND OBSERVABILITY

Teach:

- Latency budgets
- Stage timings
- Ingestion time
- Embedding time
- Retrieval time
- Reranking time
- Generation time
- p50
- p95
- Caching
- Batching
- Index tuning
- Candidate count
- Token budget
- Context efficiency
- Model cost
- Embedding cost
- Storage cost

Teach observability:

- Trace
- Span
- Request ID
- Retrieval scores
- Retrieved chunk IDs
- Filter configuration
- Rerank scores
- Prompt version
- Model version
- Latency
- Cost
- Errors

Include a latency/cost calculator.

## CHAPTER 21 — DEBUGGING RAG SYSTEMS

Use symptom → possible cause → test → fix.

Examples:

- No documents retrieved
- Wrong documents retrieved
- Relevant chunks missing
- Answer is incorrect
- Answer is fabricated
- Citation is wrong
- Old answer
- Conflicting answer
- Unauthorized data returned
- Slow response
- Expensive response
- Poor table retrieval
- Chunk splits facts
- Dense retrieval misses exact code
- BM25 misses paraphrases
- Hybrid worse than individual retriever
- Reranker worsens results
- Too many context tokens

Include:

- Decision trees
- Debug flowcharts
- Checklist
- Test commands
- Root-cause methodology

## CHAPTER 22 — INTERVIEWS, CHEAT SHEETS AND CAREER

Provide:

- 60+ RAG interview questions
- Beginner questions
- Intermediate questions
- Advanced questions
- System-design questions
- Troubleshooting questions
- Scenario questions
- Mathematical questions
- Evaluation questions
- Security questions
- Answers
- Follow-up questions

Include:

- Quick reference cheat sheets
- Glossary
- Acronym index
- Architecture comparison tables
- Interview preparation
- Resume/project presentation guidance
- Technical storytelling
- Portfolio strategy
- Learning progression

References must use verified sources.

---

# 7. TIER CLASSIFICATION

Use the following tiers.

## Tier A+ — Deep Mastery

Chapters:

    4
    7
    8
    9
    10
    11
    12
    13
    14

These are the nine designated deep chapters, with the CORE EIGHT represented by eight pillar topics and Chapter 10 serving as the dedicated dense-vs-sparse comparison.

Minimum per Tier A+ chapter:

- 4,500 substantive words
- At least 6 meaningful content pages or equivalent depth
- At least one detailed numeric example
- At least one meaningful diagram
- Interactive lab
- Python implementation
- Tests
- Experiment
- Debugging section
- Interview section
- Trade-off analysis

Do not pad word count.

## Tier A — Strong Practical Understanding

Chapters:

    2
    3
    5
    6
    15
    16
    17
    19
    20
    21

Minimum per Tier A chapter:

- 3,000 substantive words
- At least 5 meaningful content pages or equivalent depth
- Practical examples
- Diagram
- Code where relevant
- Test or validation
- Failure modes
- Self-check

## Tier B — Professional Foundation

Chapters:

    1
    18
    22

Include enough depth for useful practical knowledge, not filler.

## Tier C — Orientation

Only orientation or supporting topics may use Tier C.

Do not downgrade essential RAG concepts to superficial orientation.

---

# 8. TEACHING QUALITY STANDARD

Every chapter must use the following learning structure.

## 8.1 Chapter header

Include:

- Chapter number
- Chapter title
- Tier
- Short summary
- Reading time
- Prerequisites

## 8.2 In 30 seconds

Provide 2–4 important takeaways.

## 8.3 Explain from first principles

Start simple.

Define unfamiliar terms.

Explain why the concept exists before teaching implementation.

Use an analogy, then identify where the analogy breaks.

## 8.4 Detailed technical explanation

Move from conceptual to engineering-level depth.

## 8.5 Diagram

Provide a relevant diagram.

Do not use decorative diagrams that add no learning value.

## 8.6 Worked example

Use real numeric values.

Show each calculation.

Do not skip intermediate steps.

## 8.7 Practical implementation

Provide relevant code.

Explain what each important section does.

## 8.8 Interactive lab

The lab must illustrate the actual concept.

## 8.9 Watch-outs

Explain limitations and mistakes.

## 8.10 Self-check

Provide 2–3 questions.

Answers should reveal themselves interactively, with the explanation.

## 8.11 Navigation

Provide:

- Previous
- Next
- Related chapters
- Related labs
- Glossary links

CORE EIGHT chapters must additionally include full engineering treatment, experiments, debugging, tests, and interview questions.

---

# 9. INTERACTIVE HANDBOOK EXPERIENCE

## 9.1 Main layout

Create a polished three-region learning layout:

### Top bar

- Breadcrumb
- Chapter title
- Page number
- Search
- Theme toggle
- Help
- Progress indicator

### Left navigation

- Chapter tree
- Part sections
- Progress
- Collapse control
- Search results

### Main content

- Chapter material
- Diagrams
- Code
- Numeric examples
- Labs
- Quizzes

### Right region

- Diagram
- Lab
- Key concept
- Related references

### Bottom navigation

- Previous page
- Next page
- Previous chapter
- Next chapter

Adapt layout to screen size.

## 9.2 Navigation

Implement:

- Chapter landing cards
- Chapter navigation tree
- Page navigation
- Hash-based routing
- Deep links
- Browser back/forward
- Reload persistence
- Breadcrumbs
- Next-up suggestions

Use meaningful hash routes such as:

    #/c11/rrf-formula

Navigation must work under file://.

## 9.3 Keyboard shortcuts

Implement:

    ← / →             Previous / Next page
    Shift + ← / →      Previous / Next chapter
    Home / End        Chapter start / end
    [ / ]             Previous / Next chapter
    ↑ / ↓             Scroll
    Space             Scroll
    PageUp/PageDown   Scroll
    /                 Search
    Ctrl/Cmd + K      Search palette
    M                 Map
    O                 Outline
    F                 Focus mode
    T                 Theme
    ?                 Help
    Esc               Close overlays

Ignore shortcuts when focus is inside:

- Input
- Select
- Textarea
- Contenteditable
- Slider
- Tablist
- Search palette
- Dialog

Ignore shortcuts when modifiers conflict.

Settings must include (a) a switch to disable all single-key shortcuts (M, O, F, T, ?, /, [ and ]), required by WCAG 2.1.4, and (b) a switch to restore native Home/End scrolling.

At chapter boundaries:

- Do not break navigation.
- Announce state.
- Preserve focus.

## 9.4 Accessibility

Implement:

- Semantic HTML
- Keyboard navigation
- Visible focus
- Screen-reader labels
- ARIA live region
- Accessible diagrams
- Reduced motion
- Sufficient contrast
- Accessible tables
- Accessible forms
- Keyboard-operable labs

When a page changes:

- Update URL.
- Scroll to top appropriately.
- Focus the page heading without causing an unwanted jump.
- Announce `Page n of N`.

## 9.5 Mobile interactions

Implement touch swipe for page navigation.

Ignore swipe when interacting with:

- Code
- Tables
- Labs
- Inputs
- Interactive controls

Minimum touch target:

    44px

## 9.6 Learning utilities

Implement:

- Search
- Search highlights
- Glossary
- Glossary popovers
- Quizzes
- Flashcards
- Progress tracking
- Resume reading
- Bookmarks
- Notes where feasible
- Chapter map
- Print all chapters
- Settings
- Export progress
- Import progress
- Reset progress

## 9.7 Local storage

Use localStorage defensively.

Handle:

- Storage unavailable
- Storage quota errors
- Malformed saved data
- Old schema
- Import errors

Progress export/import must use a versioned schema.

Do not silently destroy existing progress.

Reset must require a clear confirmation.

---

## 9.8 Defects seen in earlier builds: avoid

- No leftover scaffolding text and no leaked brief references (such as phase names or section numbers) in learner-facing text.
- A PAGE is one sub-topic with one main idea (target about 120-150 pages). Every counter ("Page n of N", chapter totals, progress) is computed from the real page list.
- Every badge and status label has a visible legend.
- Progress changes only through learner actions (tick, quiz pass, lab task), never by merely visiting a page.
- Reset must really reset: write state on every change and keep a reset marker so a reload cannot resurrect old progress.

---

# 10. DESIGN SYSTEM — TEAL ATLAS

Create a premium, modern, editorial technical handbook.

The visual identity should feel like:

- A professional engineering atlas
- A high-quality technical textbook
- A modern AI research interface
- A calm and sophisticated learning environment

Avoid:

- Excessive gradients
- Glassmorphism
- Gold-heavy styling
- Unnecessary animations
- Generic AI dashboard appearance
- Overcrowded layouts

## 10.1 Light theme

    Background:       #F3F7F6
    Surface:          #FFFFFF
    Raised:           #E8F0EE
    Border:           #D3E0DD
    Primary ink:      #0E2A2F
    Muted text:      #4B6469
    Teal:             #0B7A75
    Coral:            #C93F2B

## 10.2 Dark theme

    Background:       #061A1D
    Surface:          #0C2529
    Raised:           #12343A
    Border:           #1F4A51
    Primary ink:      #E6F4F2
    Muted text:      #8FB0B3
    Teal:            #2DD4BF
    Coral:            #FF7A66

## 10.3 Stage colors

Use consistent stage colors.

- Load — Indigo
- Chunk — Amber
- Embed — Purple
- Store / Index — Blue
- Query — Pink
- Dense — Blue
- Sparse — Green
- Filter — Lime
- Hybrid — Teal
- Rerank — Orange
- Grounding / Generate — Coral
- Evaluate — Slate

Always include textual labels, not color alone.

Reference values (fill and rail colours only; never use them as text on light backgrounds, several fail 4.5:1): Load #5B6EE1, Chunk #F2A516, Embed #8A5CF5, Store/Index #1E9BE8, Query #E8498C, Dense #3A6FF0, Sparse #1FA971, Filter #7CB518, Hybrid #0B7A75, Rerank #F26B21, Grounding #FF7A66 (text #C93F2B), Evaluate #475569. Store/Index and Dense must not render as the same blue. Pair every stage with its own icon and label. Do not claim colour-blind safety: under simulated deuteranopia Filter/Rerank and Embed/Dense are nearly indistinguishable, so rely on icon and label.

## 10.4 Typography

Use system sans-serif fonts.

Target:

    Body: 17px
    Line height: 1.65
    Max text width: 70ch

Use clear typography hierarchy.

## 10.5 Cards

- 16px spacing
- Subtle borders
- Colored rails
- Tinted backgrounds
- Clear grouping
- Comfortable whitespace

Use dotted grid elements only when they add visual meaning.

## 10.6 Code blocks

Include:

- Language label
- Line numbers when useful
- Copy button
- Syntax highlighting
- Clear execution status
- Evidence classification

Do not mislabel code as tested.

## 10.7 SVG diagrams

All diagrams must:

- Be inline SVG
- Have title and description
- Be accessible
- Scale responsively
- Support zoom where practical
- Include static fallback
- Avoid external resources

---

# 11. FIFTEEN INTERACTIVE BROWSER LABS

All labs must be functional.

Every lab must:

- Have a Reset button.
- Validate inputs.
- Handle edge cases.
- Support keyboard interaction.
- Avoid NaN or Infinity.
- Include explanations.
- Provide a static fallback.
- Clearly state what it demonstrates.
- Clearly state what it does not demonstrate.
- Use real calculations when possible.

## LAB 1 — CHUNKING EXPLORER

Explore:

- Fixed chunking
- Recursive chunking
- Sentence chunking
- Heading-aware chunking

Controls:

- Chunk size
- Overlap
- Strategy

Show:

- Original text
- Chunk boundaries
- Chunk count
- Chunk lengths
- Overlap
- Lost context
- Split facts
- Duplicate content

## LAB 2 — EMBEDDING AND DISTANCE

Show:

- Vector values
- Cosine similarity
- Dot product
- L2 distance
- Normalization

Provide editable vectors.

Show actual calculations.

Demonstrate unit-vector cosine/L2 equivalence.

## LAB 3 — INDEX AND ANN SIMULATION

Show:

- Exact search
- ANN search
- 2D vector plot
- IVF-like partitions
- Probe/nprobe controls
- Recall
- Work trade-off

Label it:

    SIMPLIFIED SIMULATION

Do not claim it is a production ANN index.

## LAB 4 — METADATA FILTERING

Controls:

- Filter criteria
- Pre-filter
- Post-filter
- Candidate count
- Tenant

Show:

- Candidates before filter
- Candidates after filter
- Missing relevant results
- Unauthorized-result test

## LAB 5 — BM25 LAB

Controls:

- k1
- b
- Query
- Documents

Show:

- Tokenization
- IDF
- Term frequency
- Length normalization
- Per-term contribution
- Final score

Use the real BM25 implementation.

## LAB 6 — DENSE VS SPARSE

Provide predefined queries:

- Exact identifier
- Error code
- Paraphrase
- Conceptual query
- Ambiguous query

Compare actual results on a fixed lab corpus.

## LAB 7 — HYBRID RRF LAB

Allow editable dense and sparse rankings.

Show:

- Rank positions
- RRF formula
- k
- Contributions
- Combined score
- Final ordering
- Tie-break

## LAB 8 — RERANKING

Show:

- Initial retrieval
- Top-N
- Rerank score
- Final top-k

Visualize movement between positions.

Use a transparent sample scorer unless a real reranker has been executed.

## LAB 9 — GROUNDING LAB

Allow context and answer input.

Show:

- Sources
- Source IDs
- Citation matching
- Exact quoted spans
- Missing evidence
- Unsupported claims

Clearly label heuristics.

Do not pretend lexical overlap proves semantic entailment.

## LAB 10 — EVALUATION LAB

Allow:

- Golden dataset
- Retrieval ranking
- Metric selection
- Top-k
- Evaluation threshold

Show:

- Hit@k
- Recall@k
- Precision@k
- MRR
- nDCG
- Ablation
- Regression gate

## LAB 11 — PATTERN SELECTOR

Select use case and constraints.

Recommend an architecture.

Explain:

- Why
- Trade-offs
- Complexity
- Cost
- Latency
- Security
- Alternatives

## LAB 12 — PIPELINE STEPPER

Step through a scenario such as password reset.

Show:

- Query
- Retrieval
- Ranking
- Context
- Generation
- Citation

## LAB 13 — PROJECT STRUCTURE EXPLORER

Explore folders and files.

Click files to see:

- Responsibility
- Dependencies
- Input
- Output
- Tests

## LAB 14 — LATENCY AND COST CALCULATOR

Use explicit assumptions.

Calculate:

- Embedding cost
- Retrieval time
- Reranking time
- Generation time
- Token usage
- Request cost
- Daily/monthly estimates

Clearly label estimates.

## LAB 15 — RESULTS LEDGER GENERATOR

Allow learners to enter:

- Experiment
- Dataset
- Queries
- Configurations
- Metrics
- Findings
- Limitations
- Evidence classifications

Generate a Markdown experiment report.

---

# 12. EVIDENCE CLASSIFICATION — EXACTLY FIVE

Use these five classifications consistently across teaching pages, labs, experiments, code examples, reports, and final audit.

Do not introduce alternative evidence-status badges.

## 12.1 IMPLEMENTATION VERIFIED

The implementation passed its defined tests.

Requirements:

- Test names
- Expected results
- Actual results
- Test output or trace

This does not imply benchmark superiority or production readiness.

## 12.2 MEASURED ON THIS CORPUS

An experiment was executed on an identified dataset and query set.

Requirements:

- Corpus identified
- Query set identified
- Configuration recorded
- Raw results available
- Reproducibility information

Conclusions apply only to tested corpus and conditions.

## 12.3 ILLUSTRATIVE

Manually constructed teaching example.

It is not an experimental measurement.

## 12.4 NOT MEASURED

Experiment not executed.

No performance conclusion may be made.

## 12.5 EXTERNAL EVIDENCE

Claim supported by verified primary source, official documentation, or original research.

Requirements:

- Source
- Specific claim
- Verification date
- Relevant source section or citation

Do not confuse:

- Implementation correctness
- Experimental performance
- General applicability

These are different things.

Execution mode may be described as supplementary text, for example:

    IMPLEMENTATION VERIFIED — local mock mode

But the evidence classification itself must be one of the five defined labels.

---

## 12.6 Labels for code and requirements

Every code block carries exactly one of the five evidence labels, plus optional requirement tags (REQUIRES LOCAL INSTALL, REQUIRES CREDENTIALS, REQUIRES NETWORK, REQUIRES GPU, SIMPLIFIED SIMULATION, HEURISTIC). Mapping: executed with recorded test output = IMPLEMENTATION VERIFIED; pseudocode or a hand-written snippet = ILLUSTRATIVE; code not run in this build = ILLUSTRATIVE with the text "NOT RUN", never VERIFIED. NOT MEASURED applies only to experiments. If the network is unavailable, list references as UNCHECKED in reports/ and do not label them EXTERNAL EVIDENCE. Show a visible legend.

---

# 13. REFERENCE PYTHON PROJECT — ENGINEERING REQUIREMENTS

Build a real working reference project.

## 13.1 Default mode

The project must work in mock mode.

    No credentials required.
    No API key required.
    No cloud dependency.
    No model download required for the basic smoke test.

## 13.2 Architecture

Implement modules for:

- Ingestion
- Parsing
- Cleaning
- Chunking
- Metadata
- Embeddings
- Vector storage
- Exact search
- ANN interface
- Dense retrieval
- Sparse retrieval
- Hybrid retrieval
- RRF
- Filtering
- Reranking
- Prompt construction
- Grounding
- Citations
- Abstention
- Evaluation
- API
- Logging
- Configuration

## 13.3 Ingestion

Support practical document formats where dependencies are appropriate (also DOCX, and a URL/website loader that is OFF by default and labelled REQUIRES NETWORK):

- TXT
- Markdown
- HTML
- CSV
- PDF

Document:

- Optional dependencies
- Local installation requirements
- Limitations
- Failure behavior

## 13.4 Chunking

Implement:

- Fixed-size
- Recursive
- Sentence-aware
- Heading-aware
- Parent-child support

Use token-aware approaches where available.

If a character-based fallback is used, explicitly label it.

## 13.5 Embeddings

Create an embedding interface.

Support:

- Mock embedding mode
- Local embedding mode

Document:

- Model
- Version
- Dimension
- Normalization
- Cache
- First-run download
- Offline behavior

Do not require embeddings to execute the basic mock project.

## 13.6 Vector store

Implement a deterministic exact-search reference backend.

Provide FAISS (faiss-cpu) as the named optional ANN backend, plus optional adapters for ChromaDB and Pinecone (Pinecone: REQUIRES CREDENTIALS, mock-first).

Support:

- Persistence
- Metadata
- Filtering
- Document IDs
- Vector version
- Dimension validation

## 13.7 Dense retrieval

Implement:

- Similarity
- Top-k
- Optional threshold
- Metadata filters

## 13.8 Sparse retrieval

Implement BM25 from scratch.

Do not hide the core implementation behind a black-box library.

## 13.9 Hybrid retrieval

Implement:

- Dense retrieval
- Sparse retrieval
- Rank merging
- RRF
- Optional weighted fusion

## 13.10 Metadata filtering

Support:

- Equality
- IN
- Range
- AND
- OR
- NOT where appropriate

Enforce tenant and ACL filtering in the code.

## 13.11 Reranking

Provide an interface.

Options:

- Real reranker when locally available
- Transparent lexical demo reranker

Label the demo scorer:

    ILLUSTRATIVE

Do not claim a stub is a real cross-encoder.

## 13.12 Prompt templates

Store prompts separately.

Include:

- Version
- Purpose
- Context format
- Citation format
- Grounding instruction
- Abstention instruction

## 13.13 Grounding and citation

Implement:

- Source ID
- Chunk ID
- Source metadata
- Citation mapping
- Evidence association
- No-evidence behavior
- Abstention

Do not create citations to nonexistent documents.

## 13.14 LLM client

Implement:

- Mock default
- Provider interface
- Optional real provider integrations (OpenAI, Claude/Anthropic, Gemini), selected only through environment configuration

Real provider credentials must be supplied through environment configuration.

Do not hardcode secrets.

## 13.15 API

Provide a FastAPI service (Image 2 also names Flask; mention it as an alternative) with endpoints such as:

    GET /health
    POST /ingest
    POST /ask

The ask response should include, when available:

- Answer
- Citations
- Retrieved chunk IDs
- Retrieval scores
- Retrieval mode
- Trace ID
- Timing
- Evidence status

## 13.16 Logging

Provide:

- Request ID
- Trace ID
- Stage timing
- Errors
- Retrieval metadata

Redact sensitive information.

Do not log secrets.

## 13.17 Configuration

Validate configuration.

Fail with understandable messages.

Support:

- Mock mode
- Local mode
- Provider selection
- Retrieval strategy
- Chunk settings
- Top-k
- Filter settings
- Reranker settings

## 13.18 Testing

Tests must cover:

- BM25 hand-calculated score
- Tokenization
- Chunking
- Overlap
- RRF example
- Similarity
- L2
- Metadata filters
- Tenant isolation
- Citation behavior
- Abstention
- Metrics
- API
- Configuration
- Error cases

---

## 13.19 Pattern toy modules (SIMPLIFIED)

Add src/patterns/ with graph_rag.py (rule-based entity extraction, adjacency-list graph, local neighbour expansion, simple community grouping) and agentic.py (plan-act-check loop with a tool registry, evidence store, evaluator, optional memory and a hard step limit; runs on the mock LLM), each with tests. Add a "run the toy" trace panel to Lab 11. Label both SIMPLIFIED SIMULATION and state what the toys leave out.

---

# 14. SHARED CROSS-LANGUAGE ALGORITHM FIXTURES

This is a mandatory engineering requirement.

Create shared JSON fixtures for algorithms implemented in both Python and JavaScript.

Use fixtures for:

- BM25
- RRF
- Cosine similarity
- L2 distance
- Chunking
- Metadata filtering
- Retrieval metrics

The Python project and browser labs must consume the same fixtures.

Do not create separate inconsistent hardcoded examples.

## 14.1 Parity requirements

Both implementations must:

- Use the same input.
- Use the same definitions.
- Use the same edge-case rules.
- Use the same tie-break rules.
- Produce compatible results.

## 14.2 Precision

Use:

    1e-9

as a target numerical tolerance when justified.

However, do not blindly enforce impossible precision across operations that have legitimate floating-point differences.

Document:

- Rounding
- Precision
- Floating-point assumptions
- Tie-break behavior
- Sorting
- Stable IDs

Where deterministic exact parity is not appropriate, use a justified tolerance and explain it.

## 14.3 Deterministic tie-breaking

When scores are equal:

- Define stable ordering.
- Use document ID or another deterministic rule.
- Do not rely on incidental iteration order.

## 14.4 Parity tests

Run cross-language fixture tests.

Report:

- Fixture count
- Passed
- Failed
- Tolerance
- Differences
- Corrective actions

---

## 14.5 Parity scope

Parity applies to deterministic, dependency-free algorithms. Token-aware chunking that uses a Python tokenizer library is Python-only; JS parity covers character- and whitespace-token strategies. Tie-breaks compare IDs by Unicode code point (not locale), fixtures contain no NaN or Infinity, and summation order is fixed.

---

# 15. MOCK CORPUS AND GOLDEN DATASET

Create a fictional enterprise corpus.

Use a fictional company such as:

    Brightwater Systems

Create 30–50 documents and at least 200 chunks when feasible.

Topics:

- IT helpdesk
- VPN
- Error 809
- Password reset
- HR policies
- Policy versions
- API documentation
- Release notes
- Security
- Finance
- Departments
- Tenant metadata
- Product support
- Procedures
- Tables
- Headings
- Near duplicates
- Contradictions
- Outdated documents
- Prompt injection examples

Include metadata:

- document_id
- chunk_id
- department
- tenant_id
- source
- version
- updated_at
- access_level
- topic

Use synthetic data only.

Do not include real private information.

## Golden query set

Create approximately 60 queries (suggested split: exact-identifier ~10, paraphrase ~12, multi-chunk ~8, metadata-scoped ~10, version/temporal ~6, unanswerable ~8, tenant/ACL ~6, adversarial ~4). Paraphrase queries must not reuse rare words from the target chunk; record a lexical-overlap score per query. The corpus and queries are synthetic and written by the builder, so results illustrate mechanisms and are not general benchmarks.

Include:

- Answerable
- Unanswerable
- Exact keyword
- Error code
- Paraphrase
- Semantic
- Multi-document
- Contradictory
- Outdated
- Filtered
- Tenant-sensitive
- Security-related

Each query must include:

- Query
- Expected answer
- Supporting document IDs
- Supporting chunk IDs where feasible
- Category
- Answerable flag
- Difficulty
- Expected behavior

---

# 16. EXPERIMENT FRAMEWORK

Run real experiments wherever the environment permits.

Do not invent benchmark results.

If experiments cannot run, record:

    NOT MEASURED

## 16.0 Embedding availability and evidence rules

At the start of Phase 3A, test whether a local neural embedding model can actually be obtained in the build environment (network access may be limited to package registries). If yes, record model/version/dimension. If not, use a TF-IDF + truncated-SVD (LSA) embedder, label every dense result "LOCAL LSA EMBEDDINGS: not a neural model", report neural-dense results NOT MEASURED, and record the decision in DECISIONS.md. Precompute the browser embeddings with the same model as the kit.
Dense arms using the mock or hashed embedder validate the pipeline only (IMPLEMENTATION VERIFIED) and are never MEASURED evidence about dense retrieval. Generation metrics produced with the mock LLM validate the harness only and say nothing about real-model quality; real-model results are NOT MEASURED. Arm E with the lexical stub supports no claim about real rerankers.

## 16.1 Retrieval arms

Compare:

### Arm A — Dense

Dense retrieval only.

### Arm B — BM25

Sparse retrieval only.

### Arm C — Hybrid RRF

Dense + sparse using reciprocal rank fusion.

### Arm D — Weighted hybrid

Normalized scores with explicit weights.

### Arm E — Hybrid + reranking

Hybrid candidates followed by reranking.

### Arm F — Hybrid + reranking + metadata filters

Use metadata filtering.

## 16.2 Metrics

Calculate:

- Hit@k
- Recall@k
- Precision@k
- MRR
- nDCG@10
- Query-category breakdown
- Latency

Where applicable, also report:

- Context precision
- Context recall
- Faithfulness
- Citation correctness
- Abstention precision
- Abstention recall
- False answer rate

## 16.3 Answerable queries

Retrieval metrics for answerable queries must be calculated on the answerable subset.

Do not mix answerable and unanswerable questions in retrieval recall calculations.

## 16.4 Unanswerable queries

Score separately:

- Correct abstention
- Incorrect abstention
- False answer
- Abstention precision
- Abstention recall
- False answer rate

## 16.5 Security evaluation

Tenant and ACL leakage must be:

    ZERO

Any unauthorized result is a critical failure.

Do not average a leakage failure away with other metrics.

## 16.6 Metadata experiment

Arm F must be compared with Arm E on the same metadata-scoped query subset.

Do not compare different query sets and claim the filter caused the difference.

## 16.7 Chunking experiments

Compare at least:

- Three chunk sizes
- Two overlap values

Keep other variables constant.

## 16.8 Confidence intervals

Bootstrap confidence intervals may be used when the sample size is at least 20. For arm-vs-arm comparisons use a paired bootstrap on per-query differences. Latency on a few-hundred-chunk corpus is not representative of production and must be labelled so.

If sample size is smaller:

- State the sample limitation.
- Avoid overconfident interpretation.
- Do not imply statistical reliability.

## 16.9 Experiment record

Every experiment must record:

- Experiment ID
- Date
- Corpus version
- Query set version
- Number of documents
- Number of chunks
- Number of queries
- Query subset
- Embedding model/version
- Embedding dimension
- Retrieval parameters
- Reranker
- Hardware
- Software versions
- Random seed
- Metrics
- Raw results
- Limitations
- Interpretation

## 16.10 Result honesty

Results may show:

- Improvement
- No improvement
- Regression

All are acceptable.

The objective is understanding, not manufacturing superiority.

---

# 17. FIVE PRACTICAL RECIPES

Each recipe must be a working, standalone walkthrough.

## RECIPE 1 — CHAT WITH PDF

Include:

- PDF ingestion
- Parsing
- Chunking
- Embeddings
- Retrieval
- Prompting
- Citation
- UI/API
- Tests
- Evaluation

## RECIPE 2 — COMPANY KNOWLEDGE ASSISTANT

Include:

- Multiple documents
- Departments
- Metadata
- Tenant/ACL
- Filtering
- Access control
- Evaluation
- Security

## RECIPE 3 — RESEARCH PAPER SEARCH

Include:

- Paper metadata
- Abstracts
- Chunking
- Semantic search
- Citation
- Query categories
- Relevance evaluation

Provide a bundled sample corpus.

## RECIPE 4 — CUSTOMER SUPPORT RAG

Include:

- FAQ
- Product docs
- Troubleshooting
- Error codes
- Dense retrieval
- Sparse retrieval
- Hybrid retrieval
- Reranking
- Abstention
- Escalation

## RECIPE 5 — HANDWRITTEN NOTES OCR

Include:

- Image ingestion
- OCR
- Cleaning
- Layout handling
- Chunking
- Indexing
- Retrieval
- Limitations

Clearly label OCR requirements.

Each recipe must include:

- Architecture
- Setup
- Configuration
- Data
- Code
- Commands
- Test
- Expected result
- Evaluation
- Acceptance criteria
- Limitations
- Security considerations

---

# 18. OFFLINE AND DEPENDENCY BOUNDARIES

Clearly differentiate modes.

## 18.1 Offline HTML

The HTML reader must be completely offline after delivery.

Zero external resource requests during ordinary operation.

## 18.2 Python mock mode

Must work without:

- API credentials
- Cloud access
- Model downloads

## 18.3 Local embeddings

Document:

- First-run download
- Model cache
- Required disk space if known
- Execution requirements
- How to run after caching
- Offline behavior

Do not claim no network requirement if first-run model download requires internet.

## 18.4 Cloud model mode

Clearly state:

    REQUIRES CREDENTIALS
    REQUIRES NETWORK

Describe setup without exposing secrets.

## 18.5 OCR and optional integrations

Clearly document:

- Local installation
- Model download
- API credentials
- Account requirements
- Network requirements

Never claim the entire project is offline if optional or required components depend on network access.

---

# 19. BROWSER RETRIEVAL TRANSPARENCY

Clearly distinguish:

1. Real precomputed embeddings
2. Toy hashed n-gram vectors
3. Real retrieval calculations
4. Simplified simulations
5. Manually constructed illustrative rankings

A toy embedder must not be presented as equivalent to a trained embedding model.

Free-text retrieval using hashed n-gram vectors is illustrative.

Do not compare toy embedding performance against real embeddings as a controlled experiment.

The UI must label the mode honestly.

---

# 20. SECURITY AND GOVERNANCE

Implement practical defenses.

## 20.1 Prompt injection

Treat retrieved content as untrusted.

Teach:

- Indirect injection
- Instructions embedded in documents
- Source manipulation
- Retrieved content overriding prompts
- Tool-call manipulation

## 20.2 Access control

Tenant and ACL filters must be enforced by application code.

Do not rely on LLM compliance.

## 20.3 Data leakage

Protect:

- Private documents
- Secrets
- PII
- Logs
- User queries
- Retrieved chunks

## 20.4 Tools

Restrict:

- Tool access
- Permissions
- External communication
- Data export
- File operations

## 20.5 Secrets

Do not include:

- API keys
- Passwords
- Tokens
- Real `.env`

Provide:

    .env.example

## 20.6 Security tests

Include:

- Tenant isolation
- Unauthorized document retrieval
- Malicious retrieved content
- Prompt injection examples
- Unsafe tool actions
- Secret leakage
- ACL filter failures

Do not claim that prompt instructions alone provide security.

---

# 21. VERIFICATION FRAMEWORK

Create a complete verification suite.

## 21.1 HTML

Verify:

- HTML parses
- Duplicate IDs
- Missing internal targets
- Broken hash links
- Chapter count
- Page count
- Required content
- Empty sections
- Placeholder scan

## 21.2 JavaScript

Verify:

- Syntax
- Console errors
- Navigation
- State transitions
- Reset
- Import/export
- Lab calculations
- Edge cases

## 21.3 Navigation

Test:

- Keyboard
- Boundaries
- Input guards
- Browser back
- Browser forward
- Deep links
- Reload
- Focus
- Live region
- Search
- Swipe

## 21.4 Offline

Traverse all relevant functionality.

Verify:

- No external requests
- No CDN
- No external assets
- No unexpected network dependency

## 21.5 No-JavaScript

Verify:

- Content readable
- Structure intact
- Static diagrams available
- Appropriate message

## 21.6 SVG

Verify:

- Valid SVG
- ViewBox
- Title
- Description
- Responsiveness
- No external resources

## 21.7 Labs

Verify:

- Unit tests
- Boundary cases
- Invalid inputs
- Reset
- Keyboard access
- Deterministic calculations
- No NaN
- No Infinity
- Static fallback

## 21.8 Python project

In a clean environment:

1. Install requirements.
2. Run tests.
3. Run ingestion.
4. Run mock ask.
5. Run evaluation.
6. Run API smoke tests.
7. Confirm mock mode works without credentials.

## 21.9 CORE EIGHT matrix

For every pillar verify:

- Teaching
- Numeric example
- Diagram
- Lab
- Python code
- Test
- Experiment
- Debugging
- Interview
- Trade-offs
- Evidence status

Missing items fail the audit.

## 21.10 Coverage matrix

Verify:

- All six image requirements
- All 22 chapters
- Tier
- Word count
- Page count
- Labs
- Diagrams
- Code
- Tests
- References

Flag thin sections.

## 21.11 Cross-language parity

Verify shared fixtures.

Report:

- Fixture count
- Python status
- JavaScript status
- Differences
- Tolerance
- Tie-break rules

## 21.12 Change-impact testing

When a later phase modifies shared components:

1. Identify affected earlier deliverables.
2. Identify dependent tests.
3. Rerun those tests.
4. Record the impact.
5. Do not assume previous verification remains valid.

## 21.13 Accessibility

Check:

- Keyboard
- Focus
- Contrast
- Labels
- Reduced motion
- Screen-reader semantics
- Touch targets
- Mobile
- Dark theme
- Light theme
- Print

## 21.14 Performance

Measure:

- Initial render
- Navigation
- Search
- Lab interactions
- Data parsing
- Memory where practical

Report actual observations.

---

# 22. COMPLETE ZIP VERIFICATION

Before release:

1. Confirm ZIP exists.
2. Confirm ZIP is readable.
3. List contents.
4. Compare contents against the intended project.
5. Verify required source files are included.
6. Verify required configuration files are included.
7. Reject empty files.
8. Reject placeholder files.
9. Scan for secrets.
10. Confirm no real `.env`.
11. Extract into a clean temporary directory.
12. Run mock smoke tests from the extracted project.
13. Run required tests from the extracted project.
14. Confirm README instructions work from extracted structure.
15. Verify import paths.
16. Verify required sample data.
17. Verify project completeness.

Report ZIP verification separately from source-project verification.

Do not claim ZIP verification merely because a ZIP was created.

---

# 23. SOURCE IMAGE VERIFICATION

If six original images are available:

1. Inspect all six originals.
2. Compare requirements with transcriptions.
3. Confirm image-derived requirements.
4. Map each to stable requirement IDs.
5. Map requirements to teaching pages.
6. Map to diagrams/labs where appropriate.
7. Report discrepancies.
8. Record corrected technical defects.

If source images are unavailable:

    SOURCE IMAGE VISUAL VERIFICATION: NOT RUN

Do not claim visual verification.

---

# 24. PHASED BUILD EXECUTION

Build phase by phase.

Do not generate all 22 chapters at once.

Do not continue to the next phase automatically.

Data dependencies run forward only: no phase may use a corpus, golden set, metric, embedding or trace that a later phase builds.

At the end of each phase:

1. Verify the current phase.
2. Run its tests.
3. Run relevant change-impact tests.
4. Update `BUILD_STATE.md`.
5. Update the coverage matrix.
6. Update requirement traceability.
7. Update evidence classification.
8. Provide a report of no more than 10 lines.
9. Stop and wait for user approval.

Do not claim tests from future phases are required to pass during earlier phases.

---

## PHASE 1 — SHELL + BM25 PILOT

Build a complete vertical slice.

Not just the shell.

Implement:

- Offline HTML shell
- Navigation
- Chapter system
- Page template
- Search foundation
- Theme
- Responsive layout
- Build pipeline
- Requirement matrices
- Chapter 9 pilot content
- Complete BM25 teaching chapter
- BM25 L5 lab
- Python BM25 module
- Shared JSON fixtures
- Python/JavaScript parity tests
- BM25 unit tests
- Sample corpus
- Sample query
- Experiment scaffolding
- Mock-first behavior

Phase 1 must validate the entire end-to-end workflow:

    Teaching
       ↓
    Numeric Example
       ↓
    Interactive Lab
       ↓
    Python Implementation
       ↓
    Shared Fixtures
       ↓
    Automated Tests
       ↓
    Experiment
       ↓
    Verification

Requirements:

- No cloud API
- No credentials
- No model download
- No external runtime dependency

The sample chapter must be reused as the foundation for the final Chapter 9.

Do not duplicate its content later.

If the pilot is improved later:

- Preserve working functionality.
- Reuse the original.
- Identify changes.
- Rerun affected tests.

Verify Phase 1 and STOP.

## PHASE 2 — FOUNDATIONS

Implement:

- Chapters 1–2
- Pipeline stepper
- Project structure explorer
- Foundations diagrams
- Foundation labs where relevant
- Mock loader
- Mock LLM
- Demo corpus (30-50 documents, 200+ chunks) and the golden query set (Section 15)
- Retrieval metrics module with shared fixtures and hand-computed tests (Hit@k, Recall@k, Precision@k, MRR, MAP, nDCG)
- Pipeline stepper trace marked ILLUSTRATIVE until a real trace is generated in Phase 4B

Verify and STOP.

## PHASE 3A — INDEX I

Implement:

- Chapters 3–5
- Lab 1 — Chunking
- Lab 2 — Embeddings
- Ingestion code
- Chunking code
- Embedding interface
- Tests
- Chunking experiments (BM25 from Phase 1, plus the Phase 2 metrics and golden set; dense arms are added in Phase 4A)

Verify and STOP.

## PHASE 3B — INDEX II

Implement:

- Chapters 6–7
- Lab 3 — Index/ANN
- Lab 4 — Metadata filtering
- Vector store
- Metadata system
- Filter tests
- Tenant security tests

Verify and STOP.

## PHASE 4A — RETRIEVAL I

Implement:

- Chapters 8–10
- Lab 6 — Dense vs Sparse
- Dense retrieval
- Sparse retrieval
- Comparison framework
- Retrieval metrics
- Tests

Verify and STOP.

## PHASE 4B — RETRIEVAL II

Implement:

- Chapters 11–12
- Lab 7 — RRF
- Lab 8 — Reranking
- Hybrid retrieval
- Fusion
- Reranking interface
- Tests
- Ablation

Verify and STOP.

## PHASE 5 — TRUST

Implement:

- Chapters 13–14
- Lab 9 — Grounding
- Lab 10 — Evaluation
- Grounding
- Citation validation
- Golden dataset
- Evaluation engine
- CI gates
- Measured experiments

Verify and STOP.

## PHASE 6 — PATTERNS AND PROJECTS

Implement:

- Chapter 15
- Chapter 16
- Chapter 17
- Chapter 18
- Lab 11 (Labs 12-13 are built in Phase 2; finalize them here)
- Five practical recipes
- Pattern selector
- Project explorer
- Complete project walkthrough

Verify and STOP.

## PHASE 7 — PRODUCTION AND CAREER

Implement:

- Chapters 19–22
- Security
- Observability
- Performance
- Cost
- Debugging
- Interview questions
- Glossary
- Cheat sheets
- References
- Lab 14
- Lab 15

Verify and STOP.

## PHASE 8 — AUDIT AND RELEASE

Perform:

- Complete content audit
- Requirement audit
- Source-image audit
- CORE EIGHT audit
- Cross-language parity
- Test suite
- Experiment audit
- Accessibility audit
- Mobile audit
- Browser audit
- Offline audit
- Print audit
- HTML size
- ZIP verification
- Clean extraction test
- Project smoke test
- Placeholder scan
- Link scan
- Security scan
- Change-impact testing

Generate:

- Final verification report
- Coverage matrix
- Traceability matrix
- Experiment ledger
- Build state
- Release notes

Do not release until critical requirements pass or are transparently documented as not run.

---

# 25. PHASE REPORT FORMAT

After each phase, report no more than 10 lines.

Include:

- Phase
- Status
- Files created/updated
- Requirements completed
- Tests executed
- Test results
- Evidence classifications
- Known issues
- Change-impact tests
- Next phase

Do not continue without approval.

---

# 26. FINAL RELEASE REPORT

At final release, report:

## Deliverables

- HTML path
- Python project path
- ZIP path
- Recipes
- Reports

## Handbook

- Chapters
- Pages
- Tier distribution
- Actual word counts
- Estimated/actual reading time
- Diagrams
- Labs
- Quizzes
- Interview questions

## CORE EIGHT

Show a matrix of all eight pillars with:

- Chapter
- Teaching complete
- Numeric example
- Lab
- Code
- Test
- Experiment
- Debugging
- Interview
- Evidence classification

## Experiments

Report:

- Corpus
- Query set
- Configurations
- Metrics
- Actual results
- Limitations
- NOT MEASURED items

## Verification

Report actual results:

- HTML checks
- JavaScript
- Browser tests
- Offline
- No-JS
- Accessibility
- Mobile
- Python
- API
- ZIP
- Clean extraction
- Smoke tests
- Security
- Source-image audit

## Limitations

Explicitly list:

- Unimplemented features
- Unverified claims
- NOT MEASURED experiments
- NOT RUN tests
- Optional dependencies
- Cloud requirements
- Local model requirements
- OCR limitations
- Known security limitations

## Usage guide

Provide:

- How to open the HTML
- How to navigate
- Keyboard shortcuts
- How to use labs
- How to run Python
- How to run tests
- How to run mock mode
- How to run optional real-model mode
- How to reproduce experiments

---

# 27. RELEASE QUALITY GATES

The project cannot be considered complete merely because the HTML renders.

Release gates:

### Gate 1 — Content

- All 22 chapters exist.
- Required depth is present.
- CORE EIGHT complete.
- No filler.
- No missing major concepts.

### Gate 2 — Functional

- Navigation works.
- Search works.
- Labs work.
- Reset works.
- Progress works.
- Export/import works.
- Keyboard controls work.

### Gate 3 — Engineering

- Python modules implemented.
- Mock mode works.
- Tests pass.
- API smoke tests pass.
- Algorithms are verified.

### Gate 4 — Evidence

- Experiments genuinely executed or marked NOT MEASURED.
- Results are traceable.
- Sources are verified.
- Evidence labels are consistent.

### Gate 5 — Security

- No secrets.
- Tenant isolation enforced.
- ACL tests exist.
- Prompt injection risks documented.
- External tools are controlled.

### Gate 6 — Offline

- HTML has no runtime external dependencies.
- Offline behavior verified.
- No hidden network requirements.

### Gate 7 — Packaging

- ZIP is valid.
- ZIP contents verified.
- Clean extraction tested.
- README works.
- Smoke tests run from extracted project.

### Gate 8 — Accessibility and usability

- Keyboard
- Screen reader
- Focus
- Contrast
- Mobile
- Reduced motion
- Print

Any failed critical gate must be disclosed.

---

# 28. QUALITY PROHIBITIONS

Do NOT:

- Generate fake experimental results.
- Claim tests passed without running them.
- Claim source images were inspected when unavailable.
- Use placeholder chapters.
- Use generic repetitive content to satisfy word counts.
- Create decorative but useless labs.
- Use fake metrics.
- Invent citations.
- Invent package versions.
- Invent API behavior.
- Hide model download requirements.
- Hide cloud requirements.
- Label toy embeddings as real embeddings.
- Label simulated ANN as production ANN.
- Label a lexical reranker as a cross-encoder.
- Confuse cosine and L2.
- Add incompatible scores without explaining normalization.
- Compare different query subsets as controlled experiments.
- Average unauthorized-data leakage into normal performance metrics.
- Trust LLMs to enforce tenant security.
- Include credentials.
- Include real personal data.
- Continue phases without approval.
- Delete or replace the Phase 1 pilot without traceability.
- Claim release verification based on source-only checks.
- Claim ZIP validation without extracting and testing it.
- Claim production readiness from a tutorial implementation.

---

# 29. FINAL SUCCESS CRITERIA

THE RAG ATLAS is successful only when a learner can:

- Open it offline.
- Navigate it comfortably.
- Understand RAG from beginner to expert.
- Explain the entire pipeline.
- Understand chunking and metadata filtering.
- Explain dense and sparse retrieval.
- Calculate BM25.
- Understand embeddings and distance.
- Compare dense versus sparse.
- Build hybrid retrieval.
- Calculate RRF.
- Understand reranking.
- Explain grounding.
- Evaluate retrieval and generation.
- Explore all 15 labs.
- Build and run the Python mock project.
- Run tests.
- Inspect experiment results.
- Debug RAG failures.
- Understand production trade-offs.
- Explain security boundaries.
- Prepare for interviews.
- Build their own practical RAG application.

The result must feel like a premium technical learning product—not merely a generated HTML page.

---

# 30. EXECUTION INSTRUCTION

Start with:

1. Read all source requirements.
2. Inspect the six source images if available.
3. Create SPEC.md.
4. Create the requirement traceability matrix.
5. Create BUILD_STATE.md.
6. Plan Phase 1.
7. Build the complete Phase 1 vertical slice.
8. Verify Phase 1.
9. Report results in no more than 10 lines.
10. Stop and wait for approval.

**Do not generate all phases in one run.**

**Do not sacrifice correctness for speed.**

**Do not sacrifice teaching depth for aesthetics.**

**Do not sacrifice engineering rigor for impressive demonstrations.**

**Do not sacrifice evidence for completion claims.**

Build THE RAG ATLAS as a world-class, trustworthy, deeply practical, offline-first engineering and learning system.

Begin Phase 1 only.

---

# APPENDIX A — SOURCE FACTS (transcription of the six images)

Authoritative when the images are unavailable. Images are numbered in Section 3 order. Treat every number shown in the images as ILLUSTRATIVE. Note: in the images, Image 3 and Image 4 are cropped on the right edge.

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
