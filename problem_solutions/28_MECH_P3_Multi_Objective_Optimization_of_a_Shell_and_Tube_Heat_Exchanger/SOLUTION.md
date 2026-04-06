# MECH P3 - Multi-Objective Optimization of a Shell-and-Tube Heat Exchanger

## Discipline
Mechanical Engineering (MECH)

## Problem Objective
Using Python (Pymoo) or MATLAB, perform multi-objective optimization of a shell-and-tube heat exchanger simultaneously minimizing: (a) total annual cost, (b) entropy generation rate (second-law efficiency), and (c) pressure drop penalty. Design variables include tube diameter, pitch, number of baffles, and baffle spacing. Generate a Pareto front with at least 50 non-dominated solutions using NSGA-III, identify the knee-point solution, and validate using the NTU-effectiveness method.

## Full Solution Blueprint
1. Objective Functions: Code cost model (material + operating), entropy generation (S_gen), pressure drop.
2. NSGA-III: Use Pymoo library. Define design variable bounds. Run for 200+ generations.
3. Pareto Front: Visualize 3D Pareto front (3 objectives).
4. Knee-Point: Identify using Pymoo's built-in knee-point detection.
5. Validation: Check knee-point design using NTU-effectiveness formulas.

## Deliverables Package
- Optimization code
- Pareto front visualization
- knee-point analysis
- NTU-effectiveness validation

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Correct objective function formulations | 25 | Demonstrate cost, entropy, "p properly modeled; include metric table, plots, and reproducible run command. |
| NSGA-III with 50+ non-dominated solutions | 20 | Demonstrate proper optimization; convergence shown; include metric table, plots, and reproducible run command. |
| Pareto front visualization | 15 | Demonstrate clear 3d representation; include metric table, plots, and reproducible run command. |
| Knee-point identification | 15 | Demonstrate correctly identified and justified; include metric table, plots, and reproducible run command. |
| NTU-effectiveness validation | 15 | Demonstrate thermal check passes; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear design variable ranges and constraints; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Pareto front quality via hypervolume indicator. NSGA-III can converge to a poorly distributed Pareto front that clusters in one region, misrepresenting the full trade-off space. The hypervolume indicator (the volume of objective space dominated by the front) must be reported as a quantitative front quality metric, not just a visual inspection of the front plot.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Simultaneous tube and baffle geometry optimization. Optimizing tube bundle geometry while holding baffle cut and spacing fixed misses critical shell-side flow distribution interactions. Both tube and baffle design variables must be jointly optimized; decoupled optimization of tube and baffle geometry can produce designs that are locally optimal but globally suboptimal.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Nozzle and header pressure drop inclusion. In some designs, nozzle and connection losses constitute 20-40% of total pressure drop. A pressure drop model that includes only tube-side and baffle-zone losses will systematically underestimate total pressure drop, making the optimization produce non-conservative designs.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Tube vibration constraint as a hard design constraint. Fluid-elastic instability and vortex-induced tube vibration are failure modes that impose a hard limit on shell-side flow velocity for a given tube geometry and support spacing. This constraint must be incorporated as a hard bound in the optimization, not as a post-hoc check.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
5. Risk: Multi-operating-point NTU-Effectiveness validation. Heat exchangers operate over a range of flow rates and inlet temperatures in practice. NTU-Effectiveness validation at only the design point overestimates the reliability of the optimized design; validation must include at least two off-design operating points (e.g., 50% and 120% of design flow rate).
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

