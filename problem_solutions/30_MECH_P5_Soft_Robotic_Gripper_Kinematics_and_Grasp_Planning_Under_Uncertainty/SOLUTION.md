# MECH P5 - Soft Robotic Gripper Kinematics and Grasp Planning Under Uncertainty

## Discipline
Mechanical Engineering (MECH)

## Problem Objective
Model the forward and inverse kinematics of a 3-finger pneumatic soft robotic gripper using Cosserat rod theory (Python). For 10 provided objects of varying geometry and mass, develop a grasp planner selecting optimal finger pressure profiles to maximize grasp stability (Ferrari-Canny epsilon metric) while accounting for stiffness uncertainty (+-20%) using Monte Carlo simulation. Compare against a rigid-finger baseline and visualize grasp configurations in a 3D environment (PyBullet or custom).

## Full Solution Blueprint
1. Cosserat Model: Implement forward kinematics for 3 pneumatic fingers with pressure-dependent curvature.
2. Inverse Kinematics: Given target grasp configuration, find pressure profiles.
3. Grasp Planning: For each of 10 objects, find finger pressures maximizing epsilon.
4. Uncertainty Analysis: Monte Carlo (1,000 samples) varying stiffness +/-20%.
5. Rigid Baseline: Compare against rigid parallel-jaw gripper.
6. 3D Visualization: PyBullet or Matplotlib 3D showing gripper and object.

## Deliverables Package
- Kinematics model
- grasp planner
- stability metrics
- uncertainty analysis
- 3D visualization

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Cosserat rod model correct | 25 | Demonstrate proper continuum mechanics; not just rigid links; include metric table, plots, and reproducible run command. |
| Grasp planning for 10 objects | 20 | Demonstrate optimal pressure profiles per object; include metric table, plots, and reproducible run command. |
| Ferrari-Canny epsilon computed | 15 | Demonstrate correct metric; not ad-hoc stability measure; include metric table, plots, and reproducible run command. |
| Monte Carlo uncertainty analysis | 20 | Demonstrate 1,000+ samples; stiffness variation; epsilon distribution; include metric table, plots, and reproducible run command. |
| 3D visualization | 10 | Demonstrate clear visualization of grasp configurations; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate equations, assumptions, results; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Contact mechanics integration in the Cosserat model. A finger model that ignores external contact forces cannot correctly predict finger shape after the finger makes contact with an object - which is precisely the configuration in which grasp stability is evaluated. The Cosserat model must include distributed contact force boundary conditions during the grasp phase.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Friction coefficient material specificity. The Ferrari-Canny epsilon metric is sensitive to the contact friction coefficient. Using a single nominal friction coefficient across all ten grasped objects ignores the material-pair specificity of friction (rubber gripper on metal vs. rubber gripper on polished glass differ by a factor of 3-5 in ). Per-object friction must be incorporated.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Spatially varying stiffness in Monte Carlo sampling. Perturbing stiffness uniformly across an entire finger significantly underestimates the positional uncertainty produced by spatially non-homogeneous manufacturing variation (e.g., a stiffer base and softer tip). The Monte Carlo must sample spatially correlated stiffness fields, not scalar uniform stiffness.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Multiple inverse kinematics solutions. For many target tip positions, there are multiple finger configurations that achieve the same tip coordinates but with different contact force distributions. The inverse kinematics solver must enumerate or select among these solutions using a principled criterion (e.g., minimize contact normal force variance); choosing an arbitrary solution produces inconsistent grasp stability.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Dynamic load stability evaluation. The Ferrari-Canny epsilon metric is a quasi-static stability measure. It does not capture instability induced by object acceleration (e.g., a grasped object being lifted rapidly). Solutions evaluated only under static conditions may fail in dynamic operation; at least one dynamic loading scenario must be included.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

