# CH 11 | Graph Fundamentals | PART III — TRACK B: GRAPHRAG | Describe nodes, edges, properties and when a graph beats a table or a vector index.

## Nodes, edges and triples {fact}

{{d:9}}

A **node** is an entity (Person, Team, Service, Project). An **edge** is a typed, directed relationship. A **property** is a key-value on either. Facts are triples: (subject, predicate, object). A **path** is a chain of edges; its length is the number of **hops**.

| Question | Vector index | Relational table | Graph |
|---|---|---|---|
| Passages about a topic | Strong | Weak | Weak |
| Totals and filters | Weak | Strong | Weak |
| Who leads the team that owns the service Atlas depends on? | Weak (needs 3 facts joined) | Possible with joins you designed | Natural: a 3-hop path |

## Graph or not? {pattern}

Use a graph when the *relationships between* things are the question. Skip it when questions are about the text of a single document, or when your relationships are few and fixed enough for a table.

:::quiz
What is a hop?|One edge traversed along a path|One document retrieved|One LLM call|One chunk|Path length is counted in edges.
:::

# CH 12 | Knowledge Graph Engineering | PART III — TRACK B: GRAPHRAG | Design a schema and build a graph with validated, traceable facts.

## Schema first {pattern}

Define entity types (Person, Team, Division, Service, Project, Incident, Policy) and relation types (leads, owns, depends_on, part_of, caused, can_access, ...) before extraction. A schema lets you reject nonsense ("Person depends_on Policy") and keeps names consistent.

## Building the graph {ver}

{{code:graph_rag/graph_builder.py}}

{{d:11}}

## Lab 5: knowledge graph explorer {sim}

Explore the triples that the repo extracted (embedded here as data). Choose an entity to see its neighbours and the direction of each relation.

{{lab:5}}

:::quiz
Why keep provenance (the source chunk) on every edge?|So answers can cite evidence and wrong edges can be traced|To speed up traversal|To compress the graph|It is optional decoration|Provenance makes graph answers auditable.
:::

# CH 13 | Entity and Relationship Extraction | PART III — TRACK B: GRAPHRAG | Extract, normalise and validate triples, and measure extraction quality.

## The extraction steps {fact}

{{d:10}}

1. Load documents. 2. Segment text. 3. Identify entities. 4. Extract relationships. 5. Normalise names. 6. Resolve duplicates. 7. Validate. 8. Attach provenance. 9. Build. 10. Persist.

## Rule-based extraction in the repo {ver}

{{code:graph_rag/extraction.py}}

{{code:graph_rag/entity_resolution.py}}

## Measured extraction quality {meas}

On the 30 gold triples, the rules reach precision 1.00, recall 1.00, F1 1.00.

:::warn Do not celebrate that number
The rules were written *for these 14 documents*, after reading them, and a bug (the extractor read "Dr. Lina Fernandes" as the entity "Dr") was fixed by adjusting a regex while looking at the gold set. A perfect score on a fixture you wrote the rules for says nothing about unseen text. LLM extraction on real documents is typically imperfect; always sample and review it.
:::

:::quiz
Why is a perfect extraction score on this fixture not evidence of quality?|The rules were developed against the same documents|Perfect scores are impossible|Gold triples are random|F1 ignores errors|Overfitting to the fixture is the risk.
:::

# CH 14 | Knowledge Graph Storage | PART III — TRACK B: GRAPHRAG | Compare in-memory, file and database graph storage and export to Cypher.

## Storage options {pattern}

| Option | Fits | Watch for |
|---|---|---|
| In-memory graph library (repo) | Prototypes, small graphs | Rebuild time, no concurrent writes |
| JSON / file | Versioned, reproducible fixtures | No query language |
| Graph database | Large graphs, multi-user, path queries | Operations, schema migration |
| Relational tables | Simple relationships | Deep path queries get awkward |

{{code:graph_rag/graph_store.py}}

:::note Cypher, verified at the syntax level
**EXTERNAL EVIDENCE**, checked 2026-12-13 in the Neo4j Cypher manual ([patterns](https://neo4j.com/docs/cypher-manual/current/patterns/index.html)): nodes are written with parentheses and relationships with dashes and arrows, for example the pattern `()-->()<--()`; patterns are used inside a `MATCH` clause. The repo *generates* Cypher text from the graph; that text was **not executed** against a database in this project.
:::

:::quiz
The repo exports Cypher text. What was verified about it?|It is generated and unit-tested as text, but never run on a database|It was benchmarked at scale|It was deployed|It was certified by Neo4j|Honest scope of the export.
:::

# CH 15 | Community Detection and Summarisation | PART III — TRACK B: GRAPHRAG | Explain how communities are found and summarised for global questions.

## From graph to themes {fact}

{{d:12}}

A **community** is a set of nodes more densely connected to each other than to the rest. Modularity-based algorithms (greedy modularity, Louvain, Leiden) find them. Each community gets a **report**: a short summary of its members and relationships. Global questions are answered from reports, not raw passages.

:::note Verified against the GraphRAG documentation
**EXTERNAL EVIDENCE**, checked 2026-12-13 at [microsoft.github.io/graphrag](https://microsoft.github.io/graphrag/): GraphRAG is described as "a structured, hierarchical approach" to RAG. Indexing splits text, extracts entities, relationships and claims, clusters the graph with the Leiden technique and summarises communities bottom-up (the page uses the term *community summaries*). The repo uses greedy modularity instead of Leiden and extractive rather than LLM-written reports.
:::

{{code:graph_rag/global_search.py#11-28}}

## Lab 7: community detection {sim}

{{lab:7}}

:::quiz
What are community reports used for?|Answering corpus-wide questions|Embedding queries|Chunking|Authentication|Global search reads summaries of communities.
:::

# CH 16 | GraphRAG Retrieval Strategies | PART III — TRACK B: GRAPHRAG | Choose between local, global and traversal-based retrieval.

## Local search {ver}

{{d:13}}

{{code:graph_rag/local_search.py}}

## Global search {ver}

{{d:14}}

{{code:graph_rag/global_search.py#30-49}}

:::note From the GraphRAG documentation
**EXTERNAL EVIDENCE** (checked 2026-12-13, [source](https://microsoft.github.io/graphrag/)): local search is described as "reasoning about specific entities by fanning-out to their neighbors and associated concepts"; global search as "reasoning about holistic questions about the corpus by leveraging the community summaries".
:::

## Multi-hop traversal {ver}

{{d:15}}

## Lab 6 and Lab 8 {sim}

{{lab:6}}

{{lab:8}}

:::quiz
Which GraphRAG mode answers "Which two themes dominate the strategy documents?"|Global search|Local search|Keyword search|Cypher only|It needs corpus-wide summaries.
:::

# CH 17 | GraphRAG Implementation | PART III — TRACK B: GRAPHRAG | Assemble a working GraphRAG pipeline and know where it is weak.

## The pipeline {ver}

{{code:graph_rag/pipeline.py}}

{{out:P02_graphrag_explorer}}

## Measured strengths and weaknesses {meas}

{{bench:category}}

GraphRAG scored 1.00 on cross-document and multi-hop questions where dense RAG scored 0, and it scored only 0.33 on direct questions: if no entity can be linked, it has little to traverse. It also scored 0.00 on multi-source questions that needed numbers from a table.

:::warn Failure modes to design for
Wrong entity merges, missing edges because a sentence did not match a rule, stale graph after documents change, and global answers from outdated community reports.
:::

:::quiz
Why does GraphRAG do poorly on simple direct-fact questions in the benchmark?|The answer sits in one passage without linkable entities|Graphs cannot store numbers|The LLM refuses|The graph is too large|Graph retrieval needs entities and relations to traverse.
:::
