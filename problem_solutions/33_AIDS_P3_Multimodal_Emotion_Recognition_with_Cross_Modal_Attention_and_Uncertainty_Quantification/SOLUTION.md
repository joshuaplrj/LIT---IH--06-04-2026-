# AIDS P3 - Multimodal Emotion Recognition with Cross-Modal Attention and Uncertainty Quantification

## Discipline
Artificial Intelligence & Data Science (AIDS)

## Problem Objective
Design and train a multimodal emotion recognition model fusing audio (MFCCs + spectrograms), facial action units (video frames), and text transcripts using a cross-modal transformer. Recognize 7 emotion categories on a provided MELD or IEMOCAP dataset excerpt, output calibrated uncertainty estimates via Monte Carlo Dropout or Conformal Prediction, and flag low-confidence predictions for human review. Ablate each modality's contribution and evaluate with weighted F1 and Expected Calibration Error (ECE).

## Full Solution Blueprint
1. Feature Extraction: Audio: MFCCs + mel-spectrograms. Video: facial action units (OpenFace). Text: BERT embeddings.
2. Cross-Modal Transformer: Cross-attention layers between modality embeddings.
3. Classification: 7-class softmax. Train with cross-entropy + calibration-aware loss.
4. Uncertainty: MC Dropout (30 forward passes). Flag predictions with high variance.
5. Ablation: Train text-only, audio-only, video-only, and all combinations.
6. Evaluation: Weighted F1, ECE, calibration reliability diagrams.

## Deliverables Package
- Model code
- cross-modal attention visualizations
- calibration analysis
- modality ablation report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Cross-modal attention implemented | 25 | Demonstrate not just concatenation; actual cross-attention; include metric table, plots, and reproducible run command. |
| 7-emotion classification accuracy | 20 | Demonstrate weighted f1 on test set; include metric table, plots, and reproducible run command. |
| Uncertainty quantification | 20 | Demonstrate mc dropout or conformal; ece computed; include metric table, plots, and reproducible run command. |
| Modality ablation | 15 | Demonstrate systematic; insightful analysis; include metric table, plots, and reproducible run command. |
| Attention visualizations | 10 | Demonstrate cross-modal attention maps shown; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate architecture diagram; training details; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Missing modality graceful degradation. In real deployments, one or more modalities may be unavailable (audio muted, face occluded, no transcript). The cross-modal transformer must be evaluated under each single-modality and dual-modality condition; failure to return a useful prediction under missing-modality conditions is a deployment blocker.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: MC Dropout calibration via reliability diagrams. High variance across MC Dropout forward passes indicates high epistemic uncertainty, but it does not automatically produce well-calibrated probability estimates. A reliability diagram (predicted confidence vs. empirical accuracy across confidence bins) and Expected Calibration Error must be reported; uncalibrated uncertainty estimates mislead users.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
3. Risk: Demographic fairness evaluation. Emotion recognition models trained on majority-demographic data have documented systematic accuracy disparities across gender, age, and ethnicity. Per-demographic accuracy must be reported; presenting only aggregate accuracy conceals bias that would be unacceptable in deployment.
   Control: Report per-group performance, identify worst-case disparity, and apply mitigation before final scoring.
4. Risk: Conformal prediction coverage under distribution shift. Conformal prediction coverage guarantees hold only when the test distribution matches the calibration distribution. If the model is calibrated on acted emotional expressions (IEMOCAP) but deployed on naturalistic speech, the coverage guarantee breaks. The solution must evaluate coverage under at least one distribution shift condition.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
5. Risk: Modality ablation controlling for feature dimensionality. Text features are typically lower-dimensional than spectrogram features. In an uncontrolled ablation, a modality may appear less important simply because it contributes fewer features, not because it contains less information. Ablation comparisons must control for feature dimensionality or use information-theoretic contribution measures.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

