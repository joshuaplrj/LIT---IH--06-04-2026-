# AIDS P1 - Causal Inference Engine for Spurious Correlation Detection in Healthcare Data

## Discipline
Artificial Intelligence & Data Science (AIDS)

## Problem Objective
Build a causal inference pipeline on a provided synthetic EHR dataset (10,000 patients, 50 features) that: (a) learns a causal graph using the PC or FCI algorithm, (b) identifies and removes spurious correlations caused by confounders, (c) estimates Average Treatment Effects (ATE) for 3 interventions using Inverse Probability Weighting and Double ML, and (d) quantifies the difference between correlational and causal predictions. Visualize the causal DAG, validate identifiability conditions, and discuss implications for clinical AI.

## Full Solution Blueprint
1. EDA: Explore dataset. Identify obvious correlations.
2. Causal Discovery: Run PC or FCI algorithm. Visualize learned DAG.
3. Spurious Correlation Detection: Identify correlations that disappear after conditioning on confounders.
4. ATE Estimation: For 3 interventions, estimate ATE using (a) IPW, (b) Double ML.
5. Comparison: Show correlational predictions vs. causal predictions - quantify the difference.

## Deliverables Package
- Pipeline code
- causal DAG visualization
- ATE estimates
- correlation vs. causation comparison report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Causal graph learned correctly | 25 | Demonstrate reasonable dag; matches domain knowledge; include metric table, plots, and reproducible run command. |
| Spurious correlations identified | 20 | Demonstrate explicit examples with evidence; include metric table, plots, and reproducible run command. |
| ATE estimation (both methods) | 25 | Demonstrate ipw and double ml for 3 interventions; include metric table, plots, and reproducible run command. |
| Causal vs. correlational comparison | 15 | Demonstrate quantified difference; clinical implications; include metric table, plots, and reproducible run command. |
| Visualization and documentation | 15 | Demonstrate clear dag visualization; identifiability discussed; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Edge orientation correctness. Most implementations of the PC/FCI algorithm correctly recover the skeleton (which pairs of variables are connected) but fail on the orientation step - specifically the correct identification of v-structures and their propagation rules. The causal structure must be validated orientation-by-orientation against a ground truth synthetic DAG, not just skeleton accuracy.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Ground truth validation via synthetic data. Applying IPW or Double ML to real EHR data without a known causal ground truth cannot distinguish a correct causal estimate from one that is confounded but happens to be numerically plausible. The solution must validate its causal estimators against at least one synthetic dataset where the true ATE is known.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Time-varying confounder handling. A confounder whose value changes during a longitudinal treatment course requires marginal structural models with stabilized IPW weights - standard static IPW is biased in this setting. The solution must explicitly address whether time-varying confounders are present in the EHR dataset and apply the appropriate estimator.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Apples-to-apples correlational vs. causal comparison. Comparing a simple logistic regression (correlational) against Double ML (causal) conflates model complexity with causal correctness. The comparison must use the same model class for both - e.g., a LASSO regression as the correlational baseline and Double ML with the same LASSO base learner as the causal method.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
5. Risk: EHR selection bias handling. Patients who disengage from the healthcare system (drop out of the EHR) are systematically different from those who remain, inducing selection M-bias. The FCI algorithm's selection bias handling must be explicitly applied and documented, not assumed absent.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

