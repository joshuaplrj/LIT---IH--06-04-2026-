# CSE P1 - Adaptive Distributed Graph Neural Network Scheduler

## Discipline
Computer Science & Engineering (CSE)

## Problem Objective
Design and implement a distributed task scheduler that uses a Graph Neural Network (GNN) to model inter-task dependencies in real time. The scheduler must dynamically rebalance workloads across heterogeneous nodes when failures are detected, while maintaining topological execution order. Handle at least 1,000 concurrent tasks, demonstrate fault tolerance within 200ms, and optimize for minimum makespan. Provide a simulation, complexity analysis, and a brief report on scalability trade-offs.

## Full Solution Blueprint
1. Model the DAG: Represent tasks as a directed acyclic graph. Encode node features (duration estimate, resource vector, priority) and edge features (data transfer cost).
2. GNN Inference: Train or use a pre-trained GNN to produce per-task embeddings. Use embeddings to predict optimal node assignment (classification head over available nodes).
3. Topological Scheduling: Use Kahn's algorithm to determine execution waves. Within each wave, use GNN-predicted assignments.
4. Runtime Monitoring: Heartbeat mechanism (every 50 ms). On missed heartbeat  mark node failed  re-run GNN inference on orphaned tasks  reassign.
5. Simulation: Discrete-event simulation (SimPy or custom) modeling task arrivals, execution, failures, and rebalancing.

## Deliverables Package
- Working code simulation
- complexity analysis write-up
- performance benchmarks
- design rationale (max 2 pages)
- Working simulation code handling >=1,000 tasks
- GNN model (architecture + training/inference code)
- Fault injection mechanism and recovery demonstration
- Complexity analysis (time and space for scheduling, GNN inference)
- Performance benchmarks (makespan, recovery time, throughput)
- Design rationale document (<=2 pages)

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Correct topological execution | 20 | Demonstrate no task runs before predecessors complete; include metric table, plots, and reproducible run command. |
| GNN meaningfully used | 20 | Demonstrate not just random assignment; gnn features inform decisions; include metric table, plots, and reproducible run command. |
| Fault tolerance within 200 ms | 20 | Demonstrate measured recovery time; clear failure detection; include metric table, plots, and reproducible run command. |
| 1,000+ concurrent tasks | 15 | Demonstrate simulation scale demonstrated; include metric table, plots, and reproducible run command. |
| Complexity analysis quality | 15 | Demonstrate big-o for scheduling loop, gnn forward pass, rebalancing; include metric table, plots, and reproducible run command. |
| Documentation clarity | 10 | Demonstrate architecture diagram, clear rationale; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Incremental graph mutation instability. Most GNN implementations re-run full forward passes when the dependency graph changes. A solution that cannot perform incremental updates on live graph topology changes (new task arrivals, edge removals on completion) will consistently violate the 200ms recovery window under high-throughput workloads.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
2. Risk: Task idempotency under re-dispatch. When a node failure triggers task redistribution, partially executed tasks may be re-dispatched. A solution that doesn't enforce idempotency semantics will produce double-writes or corrupted state - a correctness failure invisible to makespan metrics.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Recovery under network partition vs. node crash. Most implementations handle clean node crashes. A network partition where the node appears alive but is unreachable is a qualitatively harder fault mode that the 200ms SLA must also cover.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
4. Risk: Over-smoothing in deep dependency chains. Long sequential dependency chains produce deep GNN computation graphs. Solutions that use more than 4-5 message-passing layers without skip connections will over-smooth node embeddings, causing the scheduler to treat distinct tasks as interchangeable.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Hardware affinity-aware makespan minimization. A GNN that minimizes makespan without distinguishing GPU- from CPU-optimal tasks will produce schedules that are near-optimal on paper but severely suboptimal on heterogeneous hardware - a failure that only appears in hardware benchmarks.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

