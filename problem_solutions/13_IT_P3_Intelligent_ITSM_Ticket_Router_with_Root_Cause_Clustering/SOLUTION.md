# IT P3 - Intelligent ITSM Ticket Router with Root Cause Clustering

## Discipline
Information Technology (IT)

## Problem Objective
Develop an IT Service Management intelligent ticket processing system that: (a) classifies incoming tickets into 15 categories with >92% accuracy using NLP, (b) clusters similar active incidents to identify root causes in real time, (c) predicts ticket resolution time, and (d) auto-suggests KB articles. Train and evaluate on a provided synthetic 20,000-record ticket dataset. Build a REST API and a lightweight UI. Report classification latency, routing accuracy, and false escalation rate.

## Full Solution Blueprint
1. Classification: Fine-tune DistilBERT on 20,000-ticket dataset for 15-class classification.
2. Clustering: Embed active tickets with same model; apply HDBSCAN for root cause identification.
3. Resolution Prediction: XGBoost regressor on ticket features + predicted category.
4. KB Suggestion: Cosine similarity between ticket embedding and KB article embeddings; return top-3.
5. REST API: Flask/FastAPI endpoints for ticket submission, classification, cluster view, KB search.
6. UI: Simple web dashboard showing ticket queue, clusters, predicted resolution times.

## Deliverables Package
- Working system
- REST API
- UI demo
- model evaluation report
- business impact metrics

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Classification accuracy >92% | 25 | Demonstrate proper evaluation on held-out test set; confusion matrix; include metric table, plots, and reproducible run command. |
| Root cause clustering quality | 20 | Demonstrate meaningful clusters; not just random groupings; include metric table, plots, and reproducible run command. |
| Resolution time prediction | 15 | Demonstrate reasonable mae/rmse; comparison to baseline; include metric table, plots, and reproducible run command. |
| KB article suggestion | 10 | Demonstrate relevant suggestions; ranking quality; include metric table, plots, and reproducible run command. |
| REST API + UI | 15 | Demonstrate working endpoints; usable interface; include metric table, plots, and reproducible run command. |
| Latency and metrics reporting | 15 | Demonstrate classification latency measured; routing accuracy; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Distribution shift under organizational change. When a new technology platform is deployed or a team reorganization changes routing categories, the model encounters out-of-distribution tickets it will misclassify with high confidence. The solution must include a confidence-based abstention mechanism to surface these cases rather than routing them silently to the wrong team.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
2. Risk: Cluster merge correctness. When two independently tracked incident clusters are later discovered to share the same root cause, the system must correctly merge them without losing the investigation threads of either. Most clustering implementations lack this merge semantics and silently duplicate root cause investigations.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Resolution time predictor calibration. A predictor that correctly ranks tickets by resolution time but is systematically biased in its absolute estimates will mislead SLA management systems that rely on those predictions for staffing. Calibration must be reported (expected vs. actual resolution time across percentiles), not just ranking accuracy.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
4. Risk: Knowledge base gap detection. When no existing KB article is relevant to a ticket, the system must surface this gap explicitly rather than returning a weakly relevant article with an inflated similarity score. False KB attribution is operationally worse than no suggestion.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Ticket reassignment loop handling. Tickets that bounce between teams multiple times provide noisy, conflicting routing signals. Including such tickets in training data without explicit handling degrades routing model accuracy over time. Solutions must apply a training data filtering or reweighting strategy for multi-reassigned tickets.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

