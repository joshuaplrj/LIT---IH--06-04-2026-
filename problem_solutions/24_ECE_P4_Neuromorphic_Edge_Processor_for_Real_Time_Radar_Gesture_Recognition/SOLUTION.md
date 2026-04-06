# ECE P4 - Neuromorphic Edge Processor for Real-Time Radar Gesture Recognition

## Discipline
Electronics & Communication Engineering (ECE)

## Problem Objective
Design (at micro-architecture simulation level) a neuromorphic processor architecture using spiking neural networks (SNNs) to process 60 GHz radar point cloud streams for hand gesture recognition. The architecture must classify 10 gestures in real time (<5 ms latency), consume <10 mW (simulated), and process data in an event-driven manner. Compare SNN energy efficiency against an equivalent CNN on a standard edge GPU. Evaluate on a provided radar gesture dataset.

## Full Solution Blueprint
1. Radar Data Processing: Convert point clouds to spike trains (rate coding or temporal coding).
2. SNN Architecture: Multi-layer SNN with LIF neurons. Input layer: radar features. Hidden layers: 2-3 layers. Output: 10 gesture classes.
3. Training: Surrogate gradient descent (e.g., using snnTorch or Norse library).
4. Neuromorphic Processor Simulation: Model compute cores, spike routing, memory access. Estimate latency and power from architectural parameters.
5. CNN Baseline: Equivalent classification accuracy CNN on edge GPU (Jetson Nano or simulated).
6. Comparison: Energy per inference (mJ), latency, accuracy.

## Deliverables Package
- Architecture design document
- SNN model
- gesture recognition accuracy
- energy efficiency comparison

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| SNN model with >85% gesture accuracy | 25 | Demonstrate reasonable accuracy on provided dataset; include metric table, plots, and reproducible run command. |
| Neuromorphic architecture design | 25 | Demonstrate detailed micro-architecture; not just snn software; include metric table, plots, and reproducible run command. |
| <5 ms latency estimation | 15 | Demonstrate justified timing analysis; include metric table, plots, and reproducible run command. |
| <10 mW power estimation | 15 | Demonstrate justified power model; include metric table, plots, and reproducible run command. |
| CNN energy comparison | 10 | Demonstrate fair comparison with numbers; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate architecture diagram, design trade-offs; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: SNN training convergence characterization. Surrogate gradient methods for SNN training are sensitive to the surrogate function shape and learning rate. Training instability (loss divergence, dead neuron fraction above threshold) must be measured and reported; presenting only a converged result without characterizing stability is incomplete.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.
2. Risk: Memory access energy dominance. In neuromorphic hardware, SRAM access to retrieve synaptic weights often dominates total energy consumption. Sparse spike activity reduces compute energy but does not proportionally reduce weight memory access energy. The energy analysis must decompose compute and memory access contributions separately.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Environmental clutter robustness. Radar point clouds from gestures are easily contaminated by background motion (other people moving in the room). The gesture classifier must be evaluated under realistic background clutter conditions, not in a controlled empty-room setup.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Time-to-first-spike latency contribution. Spiking neurons require accumulation time before producing the first output spike. This temporal encoding latency adds to the total pipeline latency and must be included in the sub-5ms end-to-end measurement. Solutions that measure only inference time after the first spike have understated their total latency.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
5. Risk: Geometry variation robustness. Gesture radar patterns scale with user distance and rotate with user angle relative to the sensor. A model trained on one distance/angle configuration will fail under natural usage variation. The system must be evaluated across at least three user positions.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

