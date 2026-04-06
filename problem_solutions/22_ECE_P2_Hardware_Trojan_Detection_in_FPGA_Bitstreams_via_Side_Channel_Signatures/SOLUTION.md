# ECE P2 - Hardware Trojan Detection in FPGA Bitstreams via Side-Channel Signatures

## Discipline
Electronics & Communication Engineering (ECE)

## Problem Objective
Design a methodology to detect Hardware Trojans in provided FPGA netlists using power side-channel analysis without requiring golden reference chips. Extract power trace features during specific test vector execution, apply machine learning (SVM + dimensionality reduction) to classify Trojan-free vs. Trojan-infected circuits, and localize the suspicious logic module. Evaluate detection rate for 3 Trojan types (combinational, sequential, analog) and discuss countermeasures against adaptive Trojans mimicking legitimate power signatures.

## Full Solution Blueprint
1. Trojan Insertion: Modify FPGA netlists to include 3 Trojan types (provided or synthesized).
2. Power Simulation: Simulate power traces during test vector application (e.g., using Xilinx XPower or Python-based power estimation).
3. Feature Extraction: Statistical features (mean, variance, peaks), spectral features (FFT coefficients), temporal features (switching-activity-based).
4. ML Classification: SVM with PCA dimensionality reduction. Train on labeled Trojan/clean circuits.
5. Localization: Per-module power analysis to identify suspicious region.
6. Evasion Discussion: How adaptive Trojans could match benign power profiles (duty-cycle modulation, mimicry attacks).

## Deliverables Package
- Detection methodology
- ML model
- power trace analysis
- detection rate results
- evasion countermeasures

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| 3 Trojan types analyzed | 15 | Demonstrate distinct types with different characteristics; include metric table, plots, and reproducible run command. |
| Power trace feature engineering | 20 | Demonstrate well-chosen, justified features; include metric table, plots, and reproducible run command. |
| ML model quality | 25 | Demonstrate high detection rate; proper validation; include metric table, plots, and reproducible run command. |
| Trojan localization | 15 | Demonstrate region identified with evidence; include metric table, plots, and reproducible run command. |
| Evasion countermeasures discussion | 15 | Demonstrate thoughtful, realistic analysis; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear methodology; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Power measurement noise floor characterization. The side-channel measurement infrastructure has a finite noise floor. If the Trojan's power delta is smaller than the measurement noise, detection is impossible regardless of classifier sophistication. The noise floor must be characterized, and the minimum detectable Trojan power overhead must be stated.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Sequential Trojan trigger coverage proof. A sequential Trojan that activates only after a specific rare 32-bit input sequence has astronomically low probability of being triggered by random test vectors. The solution must prove (not assume) that its test vector set can achieve activation of the sequential Trojan with measurable frequency.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Process variation across chips. The same FPGA bitstream on two chips from the same manufacturing lot will produce different power traces due to transistor threshold voltage variation. A classifier trained on one chip must be evaluated on a different physical chip; solutions evaluated only on the training chip's power traces are fitting to manufacturing-specific noise.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Analog Trojan requires separate analysis. Power trace features optimal for detecting digital combinational and sequential Trojans are different from those for detecting analog Trojans (which manipulate clock skew or supply voltage). A single classifier applied uniformly across all three Trojan types will be suboptimal for at least one type; the solution must analyze them separately.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Evasion overhead quantification. A Trojan that spends more silicon area on power-pattern camouflage than on its malicious function is impractical. The adaptive evasion analysis must quantify the minimum camouflage overhead required to evade detection, establishing a concrete evasion-practicality boundary.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

