# EEE P3 - Stochastic Optimal Power Flow with High Renewable Uncertainty

## Discipline
Electrical & Electronics Engineering (EEE)

## Problem Objective
Formulate and solve a Stochastic Optimal Power Flow (SOPF) problem for the IEEE 30-bus test system where solar and wind generation are modeled as correlated random variables using a Gaussian Copula. Use scenario-based stochastic programming (100 Monte Carlo scenarios) to minimize expected generation cost while ensuring voltage and line flow constraints are met with 95% probability. Implement in Python (PandaPower or PyPSA), compare SOPF cost against deterministic OPF, and quantify the Value of Stochastic Solution (VSS).

## Full Solution Blueprint
1. IEEE 30-Bus: Load system data (PandaPower or PyPSA has built-in).
2. Uncertainty Modeling: Define wind/solar at selected buses. Use Gaussian Copula with Weibull (wind) and Beta (solar) marginals.
3. Scenario Generation: 100 Monte Carlo scenarios via copula sampling.
4. SOPF Formulation: Min E[cost] subject to: power balance for each scenario, V and flow limits with 95% probability (chance constraints relaxed via scenario approach).
5. Deterministic OPF: Solve using mean forecast.
6. VSS: Evaluate deterministic solution across all scenarios; compute expected cost; subtract SOPF cost.

## Deliverables Package
- Python code
- scenario generation report
- SOPF vs. OPF cost comparison
- VSS quantification

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| IEEE 30-bus model correct | 10 | Demonstrate proper bus, line, generator data; include metric table, plots, and reproducible run command. |
| Gaussian Copula scenario generation | 25 | Demonstrate correlated samples; proper marginals; include metric table, plots, and reproducible run command. |
| SOPF formulation and solution | 25 | Demonstrate correct optimization; constraints respected; include metric table, plots, and reproducible run command. |
| Deterministic OPF comparison | 15 | Demonstrate fair comparison; same system; include metric table, plots, and reproducible run command. |
| VSS quantification | 15 | Demonstrate clearly computed and interpreted; include metric table, plots, and reproducible run command. |
| Code quality and documentation | 10 | Demonstrate reproducible; well-commented; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Gaussian Copula tail validation. The copula must be validated against historical renewable generation data. If correlated extreme events (widespread simultaneous low generation during cold dark winter days) have fatter joint tails than the Gaussian Copula models, the 95% constraint satisfaction guarantee is violated precisely at the scenarios where it matters most.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
2. Risk: Per-constraint satisfaction verification. The 95% feasibility requirement must be verified for each constraint type independently (voltage bounds, line flow limits, generator capacity). A solution that satisfies voltage constraints in 99% of scenarios but line flow constraints in only 91% fails the specification even if the overall mean satisfaction rate is 95%.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Monte Carlo sample count convergence analysis. 100 scenarios is a low sample count for 5% tail probability estimation. The solution must include a convergence study demonstrating that 100 samples is sufficient for the stated precision, or must justify a larger sample count.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.
4. Risk: N-1 contingency interaction with stochastic uncertainty. The grid must remain feasible under any single line or generator outage, and this N-1 requirement interacts with the stochastic renewable uncertainty in non-trivial ways. Deterministic N-1 security must be preserved within the stochastic framework.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: VSS with recourse actions. The Value of Stochastic Solution must account for recourse - corrective actions taken after the renewable output is realized. A deterministic solution that can be cheaply corrected in real-time has a lower VSS than one requiring costly emergency dispatch. Ignoring recourse overestimates the VSS.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

