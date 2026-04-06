# AIDS P5 - Graph Foundation Model for Cross-Domain Link Prediction with Few-Shot Transfer

## Discipline
Artificial Intelligence & Data Science (AIDS)

## Problem Objective
Pre-train a Graph Transformer foundation model on 5 provided heterogeneous knowledge graphs (social, citation, biological, e-commerce, financial) using a self-supervised masked edge prediction objective. Fine-tune for link prediction on a 6th unseen target domain using only 50 labeled examples. Compare against domain-specific GNN baselines trained with full data, GraphSAGE, and a non-pretrained Graph Transformer. Analyze what structural patterns transfer across domains via attention weight visualization.

## Full Solution Blueprint
1. Data Preparation: Load 5 heterogeneous graphs. Unify node/edge feature representations.
2. Pre-Training: Graph Transformer with masked edge prediction. Joint training across 5 graphs.
3. Fine-Tuning: Freeze lower layers. Fine-tune head on 6th domain with 50 examples.
4. Baselines: Train GraphSAGE, domain-specific GNN, and non-pretrained GT.
5. Evaluation: AUC-ROC, AP@k for link prediction.
6. Transfer Analysis: Visualize attention weights; identify which patterns transfer.

## Deliverables Package
- Pre-training and fine-tuning code
- cross-domain performance comparison
- attention visualizations
- transfer analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Graph Transformer architecture | 20 | Demonstrate proper implementation; not just gcn; include metric table, plots, and reproducible run command. |
| Pre-training on 5 graphs | 20 | Demonstrate joint training; masked edge prediction; include metric table, plots, and reproducible run command. |
| Few-shot transfer to 6th domain | 20 | Demonstrate 50-example fine-tuning working; include metric table, plots, and reproducible run command. |
| Baseline comparisons | 15 | Demonstrate all 3 baselines; fair evaluation; include metric table, plots, and reproducible run command. |
| Transfer analysis with attention vis | 15 | Demonstrate insightful attention weight analysis; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear architecture; training procedure; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Masked edge pre-training information leakage. If the masking strategy removes isolated edges but leaves their triangles and higher-order structures intact, the model can infer masked edges from surviving structural patterns - this is pre-training label leakage. The masking strategy must provably prevent this and pre-training accuracy must be evaluated accordingly.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Few-shot performance variance across sample selections. With only 50 fine-tuning examples, performance is highly sensitive to which 50 examples are sampled. Results from a single seed are not informative; performance mean and variance across at least 10 random seeds and example selections must be reported.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Negative transfer detection and reporting. If pre-training on heterogeneous graph types degrades link prediction performance on the target domain compared to random initialization on the target domain alone, that is a fundamental negative transfer finding that must be reported. Selectively reporting only positive transfer cases is a form of results bias.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: High-degree node attention bias correction. In graph transformers, high-degree nodes naturally receive disproportionate attention due to their higher connectivity, regardless of semantic relevance. The attention visualization must control for degree bias before claiming that attended nodes are semantically meaningful.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Edge type encoding correctness in heterogeneous graphs. A model that encodes different edge semantic types (friendship, adversarial, professional) in an indistinguishable way in the embedding space will make systematically incorrect link predictions wherever edge semantics are contrastive. The embedding space must be verified to preserve edge type distinctions.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

