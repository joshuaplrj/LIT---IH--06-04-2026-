# EEE P5 - Wireless Power Transfer System with Foreign Object Detection

## Discipline
Electrical & Electronics Engineering (EEE)

## Problem Objective
Design a 3.3 kW inductive wireless power transfer (WPT) system at 85 kHz for EV charging (SAE J2954 compliant), including coil geometry optimization (maximize coupling coefficient k for 15 cm air gap), impedance matching network design, and a Foreign Object Detection (FOD) algorithm based on Q-factor monitoring. Simulate the complete system, analyze sensitivity to lateral coil misalignment (+-5 cm), and demonstrate FOD detection of a 100g metallic object within 200 ms.

## Full Solution Blueprint
1. Define system architecture and interfaces.
2. Implement core algorithm and constraints.
3. Build evaluation harness with reproducible metrics.
4. Stress test with edge/failure scenarios.
5. Document trade-offs and final results.

## Deliverables Package
- Coil design
- circuit simulation
- efficiency vs. misalignment curves
- FOD algorithm demonstration

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Coil design and optimization | 20 | Demonstrate k maximized; design justified; include metric table, plots, and reproducible run command. |
| Circuit simulation complete | 20 | Demonstrate impedance matching; efficiency curves; include metric table, plots, and reproducible run command. |
| FOD algorithm working | 25 | Demonstrate detects 100g object within 200 ms; include metric table, plots, and reproducible run command. |
| Misalignment analysis | 20 | Demonstrate efficiency vs. +/-5 cm lateral offset; include metric table, plots, and reproducible run command. |
| SAE J2954 compliance discussion | 15 | Demonstrate standards awareness; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: FOD vs. misaligned receiver coil discrimination. Both a foreign metallic object and a poorly aligned receiver coil reduce the transmitter's Q-factor. The FOD algorithm must discriminate between these two causes - one requires shutdown, the other requires alignment correction. Conflating them will either trigger unnecessary shutdowns or miss real hazards.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Ferrite saturation under misalignment. When the transmitter and receiver coils are laterally offset, the magnetic flux distribution concentrates asymmetrically in the ferrite core. This can cause localized ferrite saturation, which causes a catastrophic efficiency drop and heat generation. The coil optimization must include a ferrite saturation constraint evaluated across the full +/-5 cm misalignment range.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Concurrent FOD sensing during full-power transfer. Running FOD Q-factor sensing while simultaneously transferring 10 kW is more difficult than sensing in a low-power quiescent mode. The 200ms detection requirement must be demonstrated under full power transfer conditions, not in a separate sensing mode.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
4. Risk: SAE J2954 full object size matrix compliance. The standard defines detection requirements for multiple object sizes and materials. Demonstrating detection of only the representative 100g test object is partial compliance; the full size and material matrix must be evaluated.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Impedance matching network detuning over battery SOC range. The vehicle-side coil's equivalent load impedance changes as battery voltage rises during charging. This progressive detuning shifts the system away from its resonant operating point, reducing efficiency and changing the Q-factor baseline that FOD sensing relies on. The resonant tank must be evaluated across the full charging SOC sweep.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

