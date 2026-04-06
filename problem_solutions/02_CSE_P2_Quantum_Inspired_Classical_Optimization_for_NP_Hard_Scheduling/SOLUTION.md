# CSE P2 - Quantum-Inspired Classical Optimization for NP-Hard Scheduling

## Discipline
Computer Science & Engineering (CSE)

## Problem Objective
Implement a quantum-inspired Simulated Bifurcation Algorithm (SBA) on classical hardware to solve the Job Shop Scheduling Problem (JSSP) for a factory with 20 machines and 50 jobs. Compare solution quality and runtime against a standard genetic algorithm baseline. Document the QUBO encoding, convergence analysis, and visualize the Gantt chart output for the best schedule found.

## Full Solution Blueprint
1. QUBO Encoding: Define binary variables for time-slot assignment. Construct the Q matrix with objective (makespan minimization) and penalty terms for constraints.
2. SBA Implementation: Initialize N oscillators (one per binary variable). Iterate symplectic Euler steps with time-dependent driving (adiabatic schedule). At convergence, read binary solution from oscillator signs.
3. GA Baseline: Implement a standard GA with permutation encoding, OX crossover, and swap mutation. Run for a comparable wall-clock time.
4. Comparison: Table comparing solution quality (makespan), runtime, convergence speed across multiple runs.
5. Gantt Chart: Visualize the best SBA and GA schedules.

## Deliverables Package
- Code
- benchmark comparison table
- QUBO formulation document
- Gantt chart visualization
- QUBO formulation document (explicit Q matrix construction)
- SBA implementation code
- GA baseline implementation
- Benchmark comparison table (makespan, runtime, # of iterations)
- Gantt chart visualization of best schedule
- Convergence analysis (solution quality vs. iteration)

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Correct QUBO encoding | 25 | Demonstrate all constraints properly penalized; q matrix derivation shown; include metric table, plots, and reproducible run command. |
| SBA implementation fidelity | 25 | Demonstrate correct symplectic integration; adiabatic schedule; include metric table, plots, and reproducible run command. |
| Fair GA comparison | 15 | Demonstrate same wall-clock time; reasonable ga parameters; include metric table, plots, and reproducible run command. |
| Solution quality | 15 | Demonstrate makespan relative to known optimal or best-known; include metric table, plots, and reproducible run command. |
| Gantt chart correctness | 10 | Demonstrate no overlaps, correct precedence; include metric table, plots, and reproducible run command. |
| Convergence analysis | 10 | Demonstrate plots showing solution improvement over iterations; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: QUBO encoding completeness. Encoding only precedence or only machine capacity constraints (but not both simultaneously) produces a QUBO that solves a relaxed problem. Solutions must prove that all constraint types survive the encoding without being implicitly dropped.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
2. Risk: Penalty coefficient sensitivity. QUBO penalty coefficients control the trade-off between satisfying constraints and minimizing makespan. Under-tuned penalties produce high-scoring objective values that correspond to infeasible schedules - solutions must demonstrate constraint satisfaction, not just objective quality.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Equal-budget benchmark comparison. Comparing SBA and genetic algorithm by iteration count rather than wall-clock time is a systematic flaw. The comparison must be conducted at equal computational budget; SBA iterations and GA generations have very different real-time costs.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
4. Risk: Constraint violation audit on Gantt output. Visually clean Gantt charts can hide small violations (two jobs assigned to the same machine in overlapping windows by one time step). Automated constraint-checking against the full schedule is required - visual inspection is not a verification method.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
5. Risk: Convergence to infeasibility. SBA can converge to a local minimum that corresponds to an infeasible solution. A solution must include a restart or repair heuristic and must report the fraction of runs that converge to feasible schedules, not just the best-case run.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

