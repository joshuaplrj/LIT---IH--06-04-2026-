# AIDS P2 - Explainable Anomaly Detection for Financial Time Series with Concept Drift

## Discipline
Artificial Intelligence & Data Science (AIDS)

## Problem Objective
Develop an anomaly detection system for high-frequency financial transaction streams that: (a) detects anomalies using an Isolation Forest + LSTM hybrid, (b) produces SHAP-based explanations for each flagged anomaly, (c) detects and adapts to concept drift (using ADWIN or Page-Hinkley test) without full retraining, and (d) maintains <2% false positive rate. Evaluate on a provided labeled dataset of 500,000 transactions containing 3 anomaly types (fraud, flash crash, data quality errors).

## Full Solution Blueprint
1. Feature Engineering: Transaction features (amount, time delta, merchant category, velocity).
2. Isolation Forest: Train on normal transactions. Anomaly score thresholding.
3. LSTM: Sequence of recent transactions ' predict next. High reconstruction error = anomaly.
4. Hybrid Score: Combine IF and LSTM scores. Calibrate threshold for <2% FPR.
5. SHAP: Compute per-anomaly SHAP values. Visualize top features.
6. Drift Detection: Run ADWIN on anomaly score stream. On drift: retrain on recent window.

## Deliverables Package
- Detection system
- SHAP explanation module
- drift detection results
- false positive rate report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Hybrid IF + LSTM working | 25 | Demonstrate both models integrated; meaningful combination; include metric table, plots, and reproducible run command. |
| <2% FPR achieved | 15 | Demonstrate measured on test set; threshold calibrated; include metric table, plots, and reproducible run command. |
| SHAP explanations | 20 | Demonstrate per-anomaly explanations; visualized; include metric table, plots, and reproducible run command. |
| Concept drift detection and adaptation | 25 | Demonstrate adwin or page-hinkley implemented; adaptation shown; include metric table, plots, and reproducible run command. |
| 3 anomaly types identified | 10 | Demonstrate fraud, flash crash, data quality separately handled; include metric table, plots, and reproducible run command. |
| Documentation | 5 | Demonstrate clear methodology; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Contamination parameter calibration to true base rate. The Isolation Forest contamination parameter (the assumed fraction of anomalies) must be calibrated to the actual fraud base rate in the dataset - which is typically 0.1-1%, not the default 10%. Using the default will systematically mislabel borderline-legitimate transactions as normal and miss subtle anomalies at the real base rate.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.
2. Risk: Session-boundary-correct LSTM sequence construction. Transaction sequences from different user sessions must not be concatenated across session boundaries. Doing so creates spurious temporal patterns (e.g., a transaction at 11pm followed by one at 8am next day appearing as a rapid sequence) that inflate LSTM anomaly scores and degrade precision.
   Control: Use strict time-ordered splits and point-in-time features to avoid leakage.
3. Risk: SHAP approximation error bounds for hybrid models. Computing exact SHAP values for a hybrid Isolation Forest + LSTM model requires treating it as a single differentiable function, which is non-trivial. Approximation methods introduce error that must be quantified and reported; presenting approximate SHAP values without error bounds misleads users about attribution reliability.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: ADWIN sensitivity configuration for gradual fraud drift. ADWIN with default sensitivity settings detects large sudden distributional shifts but misses the gradual adversarial drift characteristic of sophisticated fraud (where fraudsters slowly evolve their patterns over weeks). The ADWIN configuration must be tuned for the expected drift rate in the application domain.
   Control: Evaluate under temporal shift and include adaptive retraining or drift detection with trigger thresholds.
5. Risk: Temporal train-test split. Evaluating the model using a random train-test split allows future transaction patterns to leak into the training set. All evaluation must use a strictly time-ordered split; random splitting produces optimistic accuracy estimates that systematically collapse when the model is deployed on truly future data.
   Control: Use strict time-ordered splits and point-in-time features to avoid leakage.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

