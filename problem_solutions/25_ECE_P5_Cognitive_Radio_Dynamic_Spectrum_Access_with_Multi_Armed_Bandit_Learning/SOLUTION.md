# ECE P5 - Cognitive Radio Dynamic Spectrum Access with Multi-Armed Bandit Learning

## Discipline
Electronics & Communication Engineering (ECE)

## Problem Objective
Implement a cognitive radio system where a secondary user (SU) dynamically accesses spectrum across 20 channels shared with primary users whose activity follows a semi-Markov model. Use Thompson Sampling multi-armed bandit with collision avoidance. Compare throughput against epsilon-greedy and UCB1 baselines under varying PU load (10%, 40%, 70% occupancy). Analyze the exploration-exploitation trade-off and plot regret convergence over 10,000 time slots.

## Full Solution Blueprint
1. PU Model: Semi-Markov process for each of 20 channels. Configurable occupancy: 10%, 40%, 70%.
2. SU Agent: Implement -greedy, UCB1, and Thompson Sampling.
3. Simulation: 10,000 time slots. SU selects one channel per slot. If PU active  collision (0 reward). If idle  successful (1 reward).
4. Throughput Comparison: Average throughput across occupancy levels.
5. Regret Plots: Cumulative regret vs. time for all 3 algorithms.
6. Analysis: Exploration-exploitation trade-off discussion; sensitivity to PU load.

## Deliverables Package
- Simulation code
- throughput comparison
- regret convergence plots
- exploration-exploitation analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Correct MAB implementations | 25 | Demonstrate all 3 algorithms properly coded; include metric table, plots, and reproducible run command. |
| Semi-Markov PU model | 15 | Demonstrate not just bernoulli; proper holding times; include metric table, plots, and reproducible run command. |
| Throughput comparison | 20 | Demonstrate fair comparison across 3 pu loads; include metric table, plots, and reproducible run command. |
| Regret convergence plots | 20 | Demonstrate clear visualization; 10,000 slots; include metric table, plots, and reproducible run command. |
| Exploration-exploitation analysis | 10 | Demonstrate insightful discussion; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear methodology; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Non-stationary regret bounds. Standard MAB regret bounds assume stationary reward distributions. Real spectrum occupancy is non-stationary (different occupancy patterns by time of day, day of week). Thompson Sampling's convergence guarantees do not directly apply in non-stationary settings; the solution must either use a sliding window variant or justify why non-stationarity does not materially affect performance.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.
2. Risk: Informed prior initialization for semi-Markov structure. Initializing Thompson Sampling with a uniform prior on channels with strong semi-Markov temporal structure leads to dramatically slower convergence than a prior informed by the known structure. The solution must justify its prior choice and evaluate convergence speed with and without structure-aware initialization.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.
3. Risk: Hard interference constraint enforcement. Accessing a channel when the primary user is present causes interference - this is a hard constraint violation, not just a foregone reward. The solution must model primary user interference as a hard constraint (with a separate missed-detection cost), not only as a reward reduction.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
4. Risk: Controlled epsilon-greedy baseline. Comparing Thompson Sampling against epsilon-greedy with a fixed arbitrary epsilon is a weak test. The epsilon-greedy baseline must use the epsilon value that maximizes its performance under the same experimental conditions; otherwise the comparison is against a misconfigured baseline.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
5. Risk: Hidden terminal effect modeling. The secondary user's ability to sense primary user activity is limited by its own location - a primary user that is active near the base station but geographically blocked from the secondary user will be invisible to sensing but will still cause interference at the base station. The sensing model must account for this hidden terminal asymmetry.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

