# AIDS P4 - Reinforcement Learning Agent for a Personalized Adaptive Learning System

## Discipline
Artificial Intelligence & Data Science (AIDS)

## Problem Objective
Build an RL-based adaptive learning system sequencing educational content for a simulated student population with diverse knowledge states, modeled using Deep Knowledge Tracing (DKT). The RL agent (PPO or A3C) must maximize long-term knowledge gain while minimizing time-to-mastery and preventing cognitive overload (>3 consecutive failed attempts). Simulate 1,000 student learning trajectories and compare against random and fixed-sequence baselines. Visualize personalized path diversity.

## Full Solution Blueprint
1. Student Simulator: DKT model simulating student responses. Diverse student population (varying prior knowledge).
2. RL Environment: State = DKT knowledge vector. Action = next content item. Reward = "(mastery) - overload_penalty.
3. PPO Training: Train for 1,000 episodes (each episode = one student trajectory).
4. Baselines: Random sequencing; fixed curriculum order.
5. Evaluation: Average knowledge gain, time-to-mastery, overload incidents.
6. Visualization: Show diversity of personalized paths.

## Deliverables Package
- RL agent code
- DKT model
- trajectory visualizations
- comparative performance report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| DKT model working | 20 | Demonstrate reasonable knowledge tracing accuracy; include metric table, plots, and reproducible run command. |
| PPO/A3C agent trained | 25 | Demonstrate converged training; reward curves shown; include metric table, plots, and reproducible run command. |
| Overload prevention | 10 | Demonstrate <3 consecutive failures enforced; include metric table, plots, and reproducible run command. |
| Baseline comparisons | 20 | Demonstrate fair comparison showing rl advantage; include metric table, plots, and reproducible run command. |
| 1,000 student trajectories | 10 | Demonstrate scale demonstrated; include metric table, plots, and reproducible run command. |
| Path diversity visualization | 15 | Demonstrate different students get different paths; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Cross-student DKT generalization. A DKT student model evaluated on held-out exercises from training students may be memorizing student-specific learning trajectories rather than general knowledge state dynamics. The DKT must be validated on a held-out set of entirely new students not seen during training.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Hard cognitive overload constraint enforcement. If the <=3 consecutive failure constraint is implemented as a soft reward penalty rather than a hard constraint, it will be systematically violated whenever the knowledge gain reward is large. The constraint must be enforced as a hard projection or barrier in the PPO training, not as a reward shaping term.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Long-horizon mastery evaluation. Evaluating the RL policy by immediate correctness rate in the next exercise will reward policies that select easy content the student can already answer. The policy must be evaluated on long-horizon mastery outcomes (fraction of students achieving mastery of the full curriculum), not short-horizon engagement proxies.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
4. Risk: Trajectory visualization including non-converging students. Reporting trajectory visualizations only for students who achieve mastery introduces selection bias. The visualization must include students who fail to converge or who plateau, to give an honest representation of the policy's coverage across diverse students.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
5. Risk: PPO policy stability across the student distribution. Reporting only mean performance across 1,000 simulated students can mask catastrophic failures for students at the extremes of the knowledge distribution (very advanced or very struggling). Policy stability - the worst-case performance percentile - must be reported alongside the mean.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

