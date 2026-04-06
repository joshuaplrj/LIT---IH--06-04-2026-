# CSE P5 - Real-Time Multi-Agent Reinforcement Learning Traffic Signal Controller

## Discipline
Computer Science & Engineering (CSE)

## Problem Objective
Design a multi-agent deep RL (MARL) system where each intersection in a 4x4 simulated grid road network is controlled by an independent RL agent. Agents must learn cooperative policies minimizing network-wide average vehicle wait time without explicit inter-agent communication (emergent cooperation). Compare against fixed-cycle and greedy single-agent baselines. Report reward curves, convergence behavior, and include a policy visualization.

## Full Solution Blueprint
1. Simulation: Set up 4x4 grid in SUMO or CityFlow with configurable traffic demand.
2. Agent Design: Independent DQN or PPO agent per intersection. State = local observation (queue lengths + current phase + neighbor phases). Action = next phase.
3. Reward: Shared reward (network-wide average wait time) or local reward with coupling.
4. Training: Train for sufficient episodes (1,000+). Use parameter sharing (all agents share weights) for efficiency.
5. Evaluation: Compare average wait time, throughput, and queue lengths against fixed-cycle and greedy baselines.
6. Visualization: Policy visualization showing learned phase patterns; reward curves; convergence plots.

## Deliverables Package
- Training code
- simulation environment
- reward/convergence plots
- policy demo
- comparative results table

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Working MARL system with 16 agents | 20 | Demonstrate all 16 intersections controlled by rl; include metric table, plots, and reproducible run command. |
| Emergent cooperation demonstrated | 20 | Demonstrate coordination without explicit communication; evidence in results; include metric table, plots, and reproducible run command. |
| Baseline comparisons | 20 | Demonstrate fair comparison with fixed-cycle and greedy; include metric table, plots, and reproducible run command. |
| Reward/convergence plots | 15 | Demonstrate clear learning curves; include metric table, plots, and reproducible run command. |
| Policy visualization | 15 | Demonstrate interpretable phase patterns; include metric table, plots, and reproducible run command. |
| Simulation fidelity | 10 | Demonstrate realistic traffic model; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Non-convergence masquerading as cooperation. Many MARL training runs exhibit cyclic policies that look cooperative in a single time-window snapshot but oscillate between configurations. Reward curves must demonstrate stable convergence, not just a favorable final-episode mean.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.
2. Risk: Reward shaping perverse incentives. A global throughput reward that is maximized by simply extending all green phases simultaneously produces trivially high throughput on an empty network. The reward function must explicitly penalize queue accumulation and enforce minimum red-phase durations.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Asymmetric traffic evaluation. Training and evaluation on uniform demand across all 16 intersections hides the hardest coordination problem. Solutions must be evaluated under asymmetric demand (a few heavily loaded corridors with light cross-traffic) where local greedy behavior diverges most from network-optimal behavior.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Single-agent failure robustness. If one intersection's controller fails or freezes, the remaining 15 agents were trained in a 16-agent environment and may behave poorly in the resulting 15-agent dynamic. The policy must degrade gracefully under partial agent failure.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
5. Risk: Green-wave baseline comparison. Fixed-cycle timers are a weak baseline. A coordinated green-wave (offset signal timing along arterials) is a classical non-trivial baseline that MARL systems frequently fail to outperform. The evaluation must include this baseline.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

