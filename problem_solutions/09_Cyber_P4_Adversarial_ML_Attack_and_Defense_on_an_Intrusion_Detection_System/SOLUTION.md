# Cyber P4 - Adversarial ML Attack and Defense on an Intrusion Detection System

## Discipline
CSE - Cybersecurity

## Problem Objective
Using the CICIDS2017 dataset, first train a high-accuracy deep learning IDS baseline. Then craft adversarial evasion attacks (FGSM, PGD, and one novel variant) causing malicious traffic to be misclassified as benign. Subsequently, implement and evaluate three defenses (adversarial training, input preprocessing, certified robustness) and measure the accuracy-robustness trade-off for each. Produce a comparative defense evaluation matrix.

## Full Solution Blueprint
1. Baseline IDS: Train CNN or DNN on CICIDS2017 features. Achieve >95% accuracy.
2. FGSM Attack: Generate adversarial malicious flows. Measure accuracy drop.
3. PGD Attack: Stronger multi-step attack. Measure accuracy drop.
4. Novel Attack: Design constraint-aware attack (e.g., only perturb features an attacker can actually control).
5. Defenses: Implement all 3. Retrain/adapt IDS with each defense.
6. Evaluation Matrix: Table showing accuracy, precision, recall, F1 for each (attack, defense) combination.

## Deliverables Package
- Attack and defense code
- comparative evaluation matrix
- novel attack description
- trade-off analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Baseline IDS accuracy | 10 | Demonstrate high accuracy on clean data; include metric table, plots, and reproducible run command. |
| FGSM and PGD attacks | 20 | Demonstrate correct implementation; measurable evasion rate; include metric table, plots, and reproducible run command. |
| Novel attack variant | 20 | Demonstrate genuinely novel; well-motivated; respects domain constraints; include metric table, plots, and reproducible run command. |
| 3 defense implementations | 25 | Demonstrate all three working; properly evaluated; include metric table, plots, and reproducible run command. |
| Comparative evaluation matrix | 15 | Demonstrate clear accuracy-robustness trade-off analysis; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate attack descriptions, defense rationale; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Transferability of the novel attack. An adversarial perturbation crafted against the white-box model it was designed for is a far weaker threat than a transferable attack. The novel attack must be evaluated for black-box transfer to at least one separately trained model architecture; white-box-only attacks overstate adversarial capability.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Physical feasibility of perturbations. Perturbing network traffic features by a small epsilon in normalized feature space can correspond to physically impossible packet values (e.g., fractional byte counts, packet sizes exceeding MTU). All adversarial examples must be verified as realizable network traffic.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Class-imbalance-correct evaluation. CICIDS2017 has a heavy class imbalance (normal traffic vastly outnumbers attack traffic). Evaluating accuracy-robustness trade-offs on a balanced subset is operationally misleading; all metrics must be computed on the original class distribution.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Adaptive adversarial evaluation of each defense. Each defense mechanism must be evaluated against an adaptive adversary that knows the defense and crafts attacks specifically to defeat it. Evaluating adversarial training only against the original FGSM/PGD attacks (which it was trained on) is circular - it does not test robustness to adaptive evasion.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Per-class certified robustness bounds. Reporting a single certified epsilon value across all traffic classes is uninformative. Different traffic classes have different natural feature distributions; a single bound is either too loose for concentrated classes or too tight for dispersed ones.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

