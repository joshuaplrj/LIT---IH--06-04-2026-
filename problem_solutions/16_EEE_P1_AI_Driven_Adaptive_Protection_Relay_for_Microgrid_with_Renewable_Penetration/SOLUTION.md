# EEE P1 - AI-Driven Adaptive Protection Relay for Microgrid with Renewable Penetration

## Discipline
Electrical & Electronics Engineering (EEE)

## Problem Objective
Design a protection relay algorithm for a simulated microgrid (modeled in MATLAB/Simulink or Python) consisting of solar PV, wind, battery storage, and load nodes. The relay must adapt overcurrent and islanding detection thresholds in real time as the generation mix changes, using a trained neural network processing voltage/current phasors. Demonstrate correct fault isolation for 4 fault types (SLG, L-L, 3-phase, high-impedance) without false trips during normal renewable transients. Compute relay operating time, sensitivity, and selectivity indices.

## Full Solution Blueprint
1. Microgrid Model: Simulate in MATLAB/Simulink or Python (pandapower + custom dynamics). Include solar PV (with inverter model), wind (DFIG), battery, and loads.
2. Fault Simulation: Inject 4 fault types at various locations. Vary renewable penetration (20%, 50%, 80%).
3. Data Collection: Record V, I phasors at relay location for each scenario. Label: fault type + location.
4. NN Training: Train MLP or 1D-CNN on phasor data. Output: {no_fault, SLG, LL, 3phase, high_impedance}.
5. Adaptive Thresholds: NN adjusts overcurrent pickup and time-dial settings based on current generation mix (inferred from voltage/frequency measurements).
6. Evaluation: Operating time, sensitivity (detect high-impedance at >90%), selectivity (no false trips during renewable transients like cloud passing).

## Deliverables Package
- Simulation model
- relay algorithm
- fault test results
- sensitivity and selectivity analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Microgrid simulation model | 15 | Demonstrate includes solar, wind, battery, loads; include metric table, plots, and reproducible run command. |
| 4 fault types correctly simulated | 20 | Demonstrate distinct fault signatures visible; include metric table, plots, and reproducible run command. |
| NN-based adaptive relay | 25 | Demonstrate meaningful use of ml; not hardcoded thresholds; include metric table, plots, and reproducible run command. |
| No false trips during transients | 20 | Demonstrate tested with renewable variability; include metric table, plots, and reproducible run command. |
| Sensitivity/selectivity metrics | 10 | Demonstrate quantitative analysis; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear architecture, relay coordination diagram; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Islanded vs. grid-connected mode transition. Fault current magnitude differs by orders of magnitude between islanded operation (low fault current from inverter-based sources) and grid-connected operation (high fault current from the utility). A relay that does not explicitly handle mode transitions will either fail to detect faults in islanded mode or false-trip on normal renewable transients in grid-connected mode.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: High-impedance fault vs. motor start transient discrimination. Both high-impedance faults and motor start transients produce non-fundamental harmonic content. The neural network must demonstrate clean discrimination between these two scenarios; conflating them is either a safety failure (missed fault) or a reliability failure (unnecessary trip).
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Neural network inference latency within the protection loop. If model inference takes 50ms on the target hardware, only 150ms remains for fault detection and circuit breaker actuation within the total protection time budget. Inference latency must be measured on the actual deployment hardware, not a development workstation.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
4. Risk: Zone selectivity under evolving fault conditions. The relay must trip the minimum protective zone containing the fault. Solutions that trip a larger zone to guarantee fault isolation cause unnecessary supply interruptions. Selectivity must be validated across all fault locations in the network topology.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Adversarial renewable transient masking. A deliberately fast-ramping renewable generator can produce a current waveform that partially masks a simultaneous fault signature. The model must be tested under concurrent normal transient + fault conditions, not just isolated fault injection.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

