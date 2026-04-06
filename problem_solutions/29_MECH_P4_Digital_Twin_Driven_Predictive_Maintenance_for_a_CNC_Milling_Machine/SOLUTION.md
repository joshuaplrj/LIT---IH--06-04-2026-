# MECH P4 - Digital Twin-Driven Predictive Maintenance for a CNC Milling Machine

## Discipline
Mechanical Engineering (MECH)

## Problem Objective
Build a digital twin (kinematic + dynamic model) of a 3-axis CNC milling machine spindle. Simulate accelerometer and acoustic emission signals under 4 tool wear states (new, slightly worn, worn, broken). Train an attention-based 1D CNN to predict tool wear state and remaining cutting time. Validate on a provided experimental dataset. Quantify prediction accuracy and inference latency, and demonstrate real-time monitoring via a dashboard updating every 500 ms.

## Full Solution Blueprint
1. Digital Twin: Simulate cutting forces as function of wear state. Generate synthetic accelerometer and AE signals.
2. Feature Engineering: Extract time and frequency domain features per 500 ms window.
3. 1D CNN + Attention: Train classifier on simulated + real data. Attention layer weights provide interpretability.
4. Validation: Test on provided experimental dataset. Confusion matrix, accuracy, inference latency.
5. Dashboard: Streamlit/Dash app consuming model output; updating visualizations every 500 ms.

## Deliverables Package
- Digital twin model
- classifier code
- validation results
- real-time dashboard demonstration

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Digital twin model fidelity | 20 | Demonstrate realistic signal generation per wear state; include metric table, plots, and reproducible run command. |
| Attention-based 1D CNN | 25 | Demonstrate working attention mechanism; not just plain cnn; include metric table, plots, and reproducible run command. |
| Classification accuracy | 20 | Demonstrate high accuracy on experimental data; include metric table, plots, and reproducible run command. |
| Real-time dashboard (500 ms updates) | 20 | Demonstrate actually updates in real-time; not static; include metric table, plots, and reproducible run command. |
| Remaining cutting time prediction | 5 | Demonstrate reasonable estimates; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear model architecture, validation methodology; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Attention region physical interpretability. If the attention mechanism weights the spindle retract phase (when no cutting occurs) heavily in its RUL prediction, that is a spurious correlation learned from coincidental temporal proximity to tool change events - it will fail under different cutting programs. Attended time regions must be verified to correspond to physically meaningful cutting phases.
   Control: Use strict time-ordered splits and point-in-time features to avoid leakage.
2. Risk: Cross-material RUL validation. A digital twin calibrated on aluminum machining will systematically underestimate tool wear rate for titanium, stainless steel, or hardened tool steel, because these materials' specific cutting energies and abrasion mechanisms are qualitatively different. The RUL model must be validated on at least one held-out workpiece material.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Break-in period modeling. New tools exhibit a rapid initial wear phase (running-in) before entering steady-state gradual wear. The digital twin must model the break-in trajectory separately from steady-state wear; conflating the two produces RUL predictions that are systematically over-optimistic immediately after tool change.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Latency measurement under CNC controller contention. The CNC controller's real-time tasks (axis interpolation, servo loops) compete with the inference pipeline for CPU resources. The 500ms end-to-end latency must be measured under concurrent CNC operation, not on an idle system.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
5. Risk: Tool material dependency in digital twin calibration. The digital twin models cutting forces using specific cutting energy parameters that differ between carbide, coated carbide, and ceramic inserts. A twin calibrated for one tool material produces incorrect force predictions and incorrect RUL estimates when a different tool material is used.
   Control: Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

