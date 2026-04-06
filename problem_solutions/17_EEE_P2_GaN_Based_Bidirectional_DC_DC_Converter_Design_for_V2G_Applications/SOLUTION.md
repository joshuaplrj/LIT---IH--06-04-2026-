# EEE P2 - GaN-Based Bidirectional DC-DC Converter Design for V2G Applications

## Discipline
Electrical & Electronics Engineering (EEE)

## Problem Objective
Design (schematic + simulation) a 10 kW bidirectional DC-DC converter using GaN HEMTs for Vehicle-to-Grid (V2G) applications, operating between a 400V battery and an 800V DC bus. Achieve >97% efficiency in both charge and discharge modes, <2% output voltage ripple, and incorporate Model Predictive Control (MPC). Simulate in MATLAB/Simulink or PLECS. Include thermal analysis (junction temperature estimation) and compare GaN vs. Si MOSFET performance.

## Full Solution Blueprint
1. Topology Selection: Dual Active Bridge (DAB) with GaN HEMTs.
2. Design: Calculate transformer turns ratio (N = V_out/V_in = 800/400 = 2:1), inductor value, dead time.
3. Simulation: MATLAB/Simulink or PLECS model with GaN SPICE models.
4. MPC Implementation: Discrete-time model; 2-3 step prediction horizon; cost function = |V_error| + |I_ripple|.
5. Thermal Analysis: Estimate junction temperature: Tj = Ta + P_loss x Rth(j-a). Compare GaN (lower losses but higher Rth) vs. Si.
6. Benchmarks: Efficiency curves (vs. load), voltage ripple, transient response.

## Deliverables Package
- Schematic
- simulation waveforms
- efficiency curves
- MPC control design
- thermal analysis
- GaN vs. Si comparison

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Converter design and schematic | 15 | Demonstrate correct topology; component values justified; include metric table, plots, and reproducible run command. |
| Simulation with >97% efficiency | 25 | Demonstrate efficiency curves for both charge/discharge; include metric table, plots, and reproducible run command. |
| MPC control implementation | 20 | Demonstrate working predictive control; not just pi; include metric table, plots, and reproducible run command. |
| <2% voltage ripple | 10 | Demonstrate measured in simulation waveforms; include metric table, plots, and reproducible run command. |
| Thermal analysis | 15 | Demonstrate junction temperature estimation with thermal model; include metric table, plots, and reproducible run command. |
| GaN vs. Si comparison | 15 | Demonstrate quantitative: efficiency, size, switching losses; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Auxiliary power inclusion in efficiency measurement. Gate driver circuits, digital controllers, and protection circuitry consume power that is not reflected in the power stage efficiency. System-level efficiency (including all auxiliary consumption) is the operationally meaningful metric; reporting power-stage-only efficiency overstates performance.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: State-of-charge extreme behavior. Battery equivalent impedance changes dramatically at near-full (high voltage, low internal resistance) and near-empty (low voltage, high internal resistance) states of charge. The MPC controller must maintain stability and efficiency at both extremes; controllers tuned at mid-SOC often become unstable at the boundaries.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Symmetric bidirectional efficiency reporting. Many implementations are optimized for charging efficiency and treat discharge as secondary. Both directions must be measured and reported separately; asymmetric efficiency is a critical V2G deployment parameter since grid injection events require high discharge efficiency.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Transient thermal analysis under pulsed V2G loads. V2G discharge events are often short high-power bursts (10 seconds at full power, then idle). Steady-state thermal analysis underestimates peak junction temperature during these pulses. Transient thermal impedance analysis is required for accurate thermal safety evaluation.
   Control: Run both steady-state and transient thermal simulations and enforce safe margins at worst operating points.
5. Risk: GaN parameter drift with temperature in the MPC model. GaN threshold voltage and on-resistance shift with junction temperature. An MPC controller using fixed device parameters will produce increasing steady-state error as junction temperature rises under load. The MPC model must include temperature-dependent device parameter updates.
   Control: Evaluate under temporal shift and include adaptive retraining or drift detection with trigger thresholds.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

