# ECE P1 - RIS-Aided 5G NR Link Budget Optimizer

## Discipline
Electronics & Communication Engineering (ECE)

## Problem Objective
Model and simulate a 5G NR mmWave communication link (28 GHz) in a NLOS indoor environment where a Reconfigurable Intelligent Surface (RIS) with 64x64 elements is deployed. Develop an optimization algorithm (gradient descent or codebook-based) configuring RIS phase shifts to maximize received SNR for a moving UE trajectory. Compare RIS-aided vs. RIS-absent throughput, simulate beam tracking latency, and analyze performance degradation under imperfect CSI estimation.

## Full Solution Blueprint
1. Channel Model: Generate Saleh-Valenzuela channels for BS-RIS and RIS-UE links. Model UE trajectory (linear path, 1 m/s).
2. Phase Optimization: For each UE position, optimize  via gradient ascent on received SNR.
3. Beam Tracking: Update phase shifts as UE moves. Measure tracking latency.
4. Comparison: SNR and throughput with and without RIS.
5. Imperfect CSI: Add estimation error (H ~ CN(0, )); evaluate SNR degradation.

## Deliverables Package
- Simulation code
- SNR improvement plots
- beam tracking analysis
- imperfect CSI impact report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Channel model correctness | 15 | Demonstrate proper mmwave propagation; ris channel formulation; include metric table, plots, and reproducible run command. |
| Phase optimization algorithm | 25 | Demonstrate working optimizer; convergence shown; include metric table, plots, and reproducible run command. |
| SNR improvement demonstrated | 20 | Demonstrate clear gain over no-ris baseline; include metric table, plots, and reproducible run command. |
| Beam tracking for moving UE | 20 | Demonstrate latency measured; smooth tracking; include metric table, plots, and reproducible run command. |
| Imperfect CSI analysis | 10 | Demonstrate quantitative degradation study; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear formulation and plots; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Phase quantization loss analysis. Physical RIS elements implement 1-bit to 3-bit phase quantization, not continuous phase shifts. Solutions that optimize continuous phase then simply round to discrete values will overestimate achievable SNR. The performance loss from quantization must be explicitly analyzed as part of the solution.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Double-blind channel estimation. In real deployments, neither the BSRIS channel nor the RISUE channel is individually observable - only the cascaded BSRISUE channel is measurable. Solutions that assume individual channel knowledge are solving a substantially easier problem than the real deployment scenario.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: LoS/NLoS boundary transitions. When a moving user crosses from NLoS to LoS, the optimal RIS configuration changes discontinuously and beam tracking must handle this discontinuous transition without link failure. Evaluating only static NLoS performance misses this critical mobility scenario.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: RIS element failure degradation. A 64x64 = 4,096 element array with a realistic 1% element failure rate will have ~41 non-functional elements. The solution must evaluate SNR degradation under this failure density and define the maximum tolerable element failure fraction.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Active relay baseline comparison. The SNR improvement claim must include a comparison against a simple active relay (amplify-and-forward repeater) placed at the same location as the RIS. RIS proponents frequently benchmark only against no-relay conditions; an active relay at the same location is a far stronger and commercially available alternative.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

