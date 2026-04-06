# MECH P2 - Physics-Informed Neural Network (PINN) for Turbulent Heat Transfer Prediction

## Discipline
Mechanical Engineering (MECH)

## Problem Objective
Train a Physics-Informed Neural Network (PINN) to predict the steady-state temperature field and Nusselt number distribution inside a 2D ribbed channel (turbulent flow, Re = 20,000) using only boundary conditions and governing PDEs as training signal - no full CFD simulation data. Evaluate prediction accuracy against a provided reference simulation result. Analyze the effect of PDE residual weight on convergence and test generalization to a different rib height.

## Full Solution Blueprint
1. Problem Setup: 2D channel with periodic ribs on one wall. Hot wall, insulated top, periodic inlet/outlet.
2. PINN Architecture: MLP (5-8 layers, 50-100 neurons each) mapping (x, y) ' (u, v, p, T).
3. Loss Function: BC loss (inlet velocity, wall temperature, no-slip) + PDE residual loss (RANS + energy equation).
4. Training: Adam + L-BFGS; 50k-100k iterations; adaptive lambda scheduling.
5. Evaluation: Compare T-field and Nu distribution against reference CFD.
6. Sensitivity: Vary lambda from 0.01 to 100; plot convergence and accuracy.

## Deliverables Package
- PINN code
- temperature field predictions
- Nusselt number comparison
- PDE weight sensitivity analysis

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| PINN correctly enforces physics | 25 | Demonstrate pde residual minimized; pdes correctly coded; include metric table, plots, and reproducible run command. |
| Temperature field accuracy | 20 | Demonstrate reasonable match to reference; include metric table, plots, and reproducible run command. |
| Nusselt number comparison | 20 | Demonstrate quantitative comparison; not just qualitative; include metric table, plots, and reproducible run command. |
| PDE weight sensitivity analysis | 15 | Demonstrate systematic study with plots; include metric table, plots, and reproducible run command. |
| Generalization to different rib height | 10 | Demonstrate transfer test attempted; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear problem setup and equations; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Turbulence closure requirement. The incompressible Navier-Stokes equations are not closed for turbulent flow without a turbulence model. The PINN must either incorporate a turbulence closure model (e.g., k- SST) as additional PDEs in the loss function, or explicitly justify which turbulence regime the solution is valid for and what closure assumption is embedded.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Adaptive collocation point sampling near geometric features. Gradients are highest near the rib geometry and channel walls. Uniform random collocation point sampling under-resolves these regions, causing systematic error where the flow physics are most complex. Adaptive sampling concentrating points near geometric discontinuities is required for accurate solutions.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Global mass conservation verification. Local satisfaction of the continuity PDE at collocation points does not guarantee global mass conservation. The integrated divergence of the velocity field over the domain must be verified to be within a stated tolerance; local-only continuity verification allows solutions that globally violate mass conservation.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Across-regime generalization testing. The rib height generalization test must include a geometry where the flow topology changes qualitatively (e.g., the critical rib height above which flow reattachment no longer occurs behind the rib). Interpolating within a single flow regime is far easier than extrapolating across a regime boundary.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Independent convergence of loss components. A combined boundary condition + PDE residual loss can converge while individual components diverge (one component's decrease masking the other's increase). Both loss components must be monitored and reported independently throughout training.
   Control: Track run-to-run stability across multiple seeds and stop only when convergence criteria are met.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

