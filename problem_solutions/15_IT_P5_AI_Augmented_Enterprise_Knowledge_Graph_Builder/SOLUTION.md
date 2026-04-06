# IT P5 - AI-Augmented Enterprise Knowledge Graph Builder

## Discipline
Information Technology (IT)

## Problem Objective
Build a pipeline ingesting unstructured enterprise documents (provided corpus: 500 text files), extracting entities and relationships via NLP (NER + relation extraction), constructing a knowledge graph in Neo4j (or equivalent), and exposing a natural language query interface. The interface must answer multi-hop relational questions with supporting evidence paths. Evaluate extraction quality (precision/recall) and answer quality on 50 benchmark questions.

## Full Solution Blueprint
1. Document Ingestion: Parse 500 text files. Preprocess (tokenize, sentence split).
2. NER: Run spaCy or transformer-based NER. Extract entities with types.
3. Relation Extraction: Use dependency parsing rules or LLM prompting to extract relations.
4. Graph Construction: Load into Neo4j using Cypher MERGE statements.
5. Query Interface: Build text-to-Cypher translator (LLM-based or template-based).
6. Evaluation: Precision/recall of extraction on annotated subset; answer quality on 50 benchmark questions.

## Deliverables Package
- Pipeline code
- populated graph database
- query interface
- extraction quality report
- benchmark Q&A evaluation

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| NER + relation extraction quality | 25 | Demonstrate precision/recall measured; reasonable accuracy; include metric table, plots, and reproducible run command. |
| Knowledge graph populated | 20 | Demonstrate non-trivial graph with meaningful structure; include metric table, plots, and reproducible run command. |
| NL query interface | 25 | Demonstrate answers multi-hop questions with evidence paths; include metric table, plots, and reproducible run command. |
| 50-question benchmark evaluation | 15 | Demonstrate systematic evaluation; not cherry-picked; include metric table, plots, and reproducible run command. |
| Pipeline architecture | 15 | Demonstrate clear, modular, documented; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Cross-document entity coreference resolution. "Project Phoenix," "the Phoenix project," and "it" across different documents must be resolved to the same graph node. A solution without coreference resolution creates duplicate nodes that fragment the graph and break multi-hop queries.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Implicit relation extraction. "Alice joined the team working on Project Phoenix" implies an AlicePhoenix relationship that no explicit relation verb captures. Solutions that extract only explicit subject-relation-object triples will miss the majority of relations in real enterprise documents.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Confidence propagation over multi-hop queries. A 4-hop query answer derived from four uncertain relation extractions should carry dramatically lower confidence than a 1-hop answer. Solutions that return multi-hop answers without degrading confidence with hop distance will present hallucinated conclusions with unwarranted certainty.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
4. Risk: Temporal versioning of relations. "Alice leads Project Phoenix" may be true as of 2023 but false by 2025. A graph without temporal versioning of relation edges cannot correctly answer time-scoped queries and will present stale relationships as current facts.
   Control: Use strict time-ordered splits and point-in-time features to avoid leakage.
5. Risk: Negation and quantifier handling in NL-to-Cypher translation. Queries such as "which projects have no dependency on Vendor X" require set-difference graph traversals that most natural language to Cypher translators handle incorrectly, silently returning empty or wrong result sets.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

