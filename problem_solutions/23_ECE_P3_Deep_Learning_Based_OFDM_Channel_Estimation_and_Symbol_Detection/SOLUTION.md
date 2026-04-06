# ECE P3 - Deep Learning-Based OFDM Channel Estimation and Symbol Detection

## Discipline
Electronics & Communication Engineering (ECE)

## Problem Objective
Implement a deep learning-based joint channel estimation and OFDM symbol detection system (replacing traditional LS/MMSE estimators) for a 5G-like OFDM system (64 subcarriers, 16-QAM, CP-OFDM). Train a transformer-based model on simulated Rayleigh fading channels with varying Doppler spreads (pedestrian, vehicular, high-speed). Evaluate BER vs. Eb/N0 against traditional baselines, analyze pilot overhead trade-offs, and demonstrate robustness to channel non-stationarity.

## Full Solution Blueprint
1. OFDM System: 64 subcarriers, 16-QAM, CP-OFDM. Configurable pilot pattern.
2. Channel Simulation: Rayleigh fading with Jake's model. 3 Doppler profiles.
3. Baseline: LS and MMSE estimators. Compute BER vs. Eb/N0.
4. Transformer Model: Input: received pilot and data symbols. Output: detected data symbols.
5. Evaluation: BER curves for all methods across Doppler spreads.
6. Pilot Overhead: Vary pilot density; show BER vs. pilot overhead trade-off.

## Deliverables Package
- Model code
- BER curves
- pilot overhead analysis
- non-stationarity robustness report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| OFDM system correctly implemented | 15 | Demonstrate proper modulation, cp, pilot insertion; include metric table, plots, and reproducible run command. |
| DL model architecture | 25 | Demonstrate transformer-based; well-designed; include metric table, plots, and reproducible run command. |
| BER performance vs. baselines | 25 | Demonstrate clear improvement over ls; competitive with mmse; include metric table, plots, and reproducible run command. |
| Multiple Doppler scenarios | 15 | Demonstrate 3 distinct mobility profiles tested; include metric table, plots, and reproducible run command. |
| Pilot overhead analysis | 10 | Demonstrate quantitative trade-off; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate system model clearly described; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Channel aging under high-mobility. The learned channel estimate degrades as the channel continues to evolve between estimation and symbol detection. The model must be explicitly evaluated under channel aging (a non-zero gap between pilot observation and data decoding), not only under the assumption that the channel is perfectly frozen during one OFDM symbol.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Pilot contamination in multi-cell settings. Pilots from adjacent cells interfere with channel estimation (pilot contamination). A deep learning receiver trained and evaluated in a single-cell setting without pilot contamination is solving an easier problem than real 5G deployment scenarios.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Transformer quadratic complexity at 5G subcarrier counts. Self-attention has O(N) complexity in the number of subcarriers. For 5G NR with 3,300 subcarriers in a 100 MHz carrier, this is computationally prohibitive. The solution must measure inference complexity and compare it to MMSE on equal hardware.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Channel model generalization. A model trained on one 3GPP channel model (e.g., TDL-C) must be evaluated on at least one other (e.g., EPA or CDL-D). Channel model mismatch is the primary real-world deployment failure mode for data-driven receivers.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Hardware impairment robustness. Phase noise, IQ imbalance, and power amplifier nonlinearity are always present in real transceivers but absent from standard simulation. The deep learning receiver must be evaluated under at least one hardware impairment scenario to validate deployability.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

