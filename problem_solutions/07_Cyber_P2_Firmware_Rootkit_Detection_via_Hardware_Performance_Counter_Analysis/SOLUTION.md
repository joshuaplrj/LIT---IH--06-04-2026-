# Cyber P2 - Firmware Rootkit Detection via Hardware Performance Counter Analysis

## Discipline
CSE - Cybersecurity

## Problem Objective
Implement a firmware-level rootkit detector that uses Hardware Performance Counters (HPCs) - cache misses, branch mispredictions, TLB flushes - as side-channel telemetry. Train a Random Forest classifier to distinguish benign firmware execution from 3 synthetic rootkit behaviors (keylogging, covert channel, privilege escalation). Achieve >90% detection rate with <5% false positives. Document the feature engineering pipeline and discuss evasion strategies a sophisticated rootkit could employ.

## Full Solution Blueprint
1. Data Collection: Run benign firmware workloads and 3 synthetic rootkit behaviors. Collect HPC readings (cache misses L1/L2/L3, branch mispredictions, TLB flushes, etc.) at fixed intervals.
2. Feature Engineering: Statistical features per window: mean, std, min, max, skewness, kurtosis of each HPC counter. Ratios: cache miss rate, branch misprediction rate.
3. Model Training: Random Forest with class labels {benign, keylogger, covert_channel, priv_escalation}. Cross-validation, hyperparameter tuning (n_estimators, max_depth).
4. Evaluation: Confusion matrix, detection rate per class, overall FPR.
5. Evasion Analysis: Discuss how a sophisticated rootkit could mimic benign HPC signatures (e.g., throttling malicious activity, adding noise operations).

## Deliverables Package
- Detection model
- feature engineering document
- evaluation report
- evasion strategy analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Feature engineering pipeline | 20 | Demonstrate well-chosen hpc features; documented rationale; include metric table, plots, and reproducible run command. |
| Random Forest model quality | 25 | Demonstrate >90% detection, <5% fpr; proper cross-validation; include metric table, plots, and reproducible run command. |
| 3 distinct rootkit behaviors | 20 | Demonstrate clearly different attack types with distinct signatures; include metric table, plots, and reproducible run command. |
| Evasion strategy analysis | 20 | Demonstrate thoughtful discussion of realistic evasion techniques; include metric table, plots, and reproducible run command. |
| Documentation | 15 | Demonstrate clear pipeline, reproducible experiments; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Dormant rootkit detection. Test setups that run the rootkit continuously are unrealistic. Real firmware rootkits lie dormant and exhibit malicious HPC patterns only briefly. The classifier must demonstrate detection capability during the short activation window, not just under sustained malicious execution.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: False positive rate across diverse workloads. A classifier tuned to benign HPC patterns from a single workload (e.g., idle system) will misclassify database workloads, video encoding workloads, or JIT compilation as malicious. False positive rates must be measured across at least three distinct legitimate workload profiles.
   Control: Calibrate thresholds on imbalanced validation data and report precision, recall, and FPR with confidence intervals.
3. Risk: Cross-microarchitecture transfer. HPC event counts for the same malicious behavior differ significantly across Intel Alder Lake, AMD Zen 3, and ARM Cortex microarchitectures due to different pipeline depths and cache geometries. A classifier trained on one microarchitecture must be evaluated (not just described) on at least one other.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Evasion overhead quantification. The evasion analysis must not remain qualitative. It must quantify the minimum additional code/compute overhead a rootkit must incur to successfully normalize its HPC signature - this establishes a concrete detectability floor and separates theoretical from practical evasion.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Background OS interrupt noise baseline. Hardware interrupts, power management events, and DMA transfers all produce HPC spikes on clean systems. The classifier's noise floor must be characterized against these legitimate events before any detection claim is meaningful.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

