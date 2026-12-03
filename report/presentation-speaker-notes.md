# Presentation speaking guide

Use the PowerPoint in `twin-jet-project-presentation.pptx`. These notes are
suggested talking points, not extra technical claims. The presentation
intentionally distinguishes analytical calculations from CFD evidence.

## 1. Title

“My project studies how the distance between two parallel circular
supersonic nozzles may affect their near-field interaction. Today I will
explain the question, the baseline and calculations, the OpenFOAM setup,
what the pilot actually demonstrated, and the work needed before I can
make final flow-physics conclusions.”

## 2. Research focus

“The controlled variable is centre-to-centre spacing divided by exit
diameter, S/D. I plan to compare 2, 3 and 4. The operating point, nozzle
geometry, solver approach, and post-processing should otherwise remain
consistent. I want to compare shock structure, pressure, velocity,
turbulent kinetic energy and a carefully defined mixing measure.”

## 3. Literature context

“Khan and co-authors experimentally studied Mach 1.6 twin jets and showed
that vortex-generator configuration can alter spreading and core length.
Xie and co-authors combined RANS and PIV for parallel round jets and
reported effects of spacing and pressure ratio on near-field interaction.
These studies motivate the question, but my setup is not an exact
reproduction of either paper.”

## 4. Baseline

“The provisional baseline is air, Mach 1.5, 20-millimetre exit diameter,
300-kelvin stagnation temperature, and atmospheric ambient pressure.
Spacing means axis-to-axis distance. The geometry contour and domain
dimensions contain additional assumptions that I need to confirm with my
guide.”

## 5. Calculations

“I used isentropic perfect-gas relations to calculate the ideal exit state,
throat estimate, Reynolds number, mass flow and momentum thrust. For
example, the estimated exit velocity is about 432.5 metres per second and
mass flow is about 0.232 kilograms per second per jet. These calculations
are useful checks for boundary conditions; they are not CFD results and
do not predict shock cells or mixing.”

## 6. Workflow and geometry

“The repository contains a parametric 3D twin-nozzle starter case. Gmsh
generates the mesh, OpenFOAM runs the compressible solver, and the fields
can be exported for ParaView. The conical angles, inlet radius, throat
land and outer-domain size were chosen to make a starter geometry because
the initial brief did not specify them.”

## 7. Numerical model

“The case targets rhoCentralFoam in OpenFOAM v1912, transient compressible
RANS, and k-omega SST. Total-pressure and total-temperature conditions
represent the inlet; the external boundaries use ambient pressure; nozzle
walls are no-slip and adiabatic. The turbulence model is an approximation,
and this setup still needs verification against the installed solver
version and suitable reference data.”

## 8. Pilot result

“I ran an S/D equals 2 startup pilot with roughly 171,600 cells. It reached
0.2 milliseconds and exported fields. However, checkMesh reported 310
underdetermined cells and a failed determinant check. The run is also too
short for a developed-flow statistical comparison. So the solver
execution worked as a pipeline test, but the mesh is not acceptable for
final results.”

## 9. Evidence status

“I can present the analytical design calculations, the case setup, and
the pilot-run diagnostics. I cannot yet present validated contours or say
which spacing produces stronger interaction or earlier merging. The
S/D=3 and S/D=4 CFD comparisons and validation have not been completed.”

## 10. Next work

“The order matters: first correct mesh quality; then verify a single jet
with conservation and stability checks; perform mesh-sensitivity and
validation; and only then run all three spacings under comparable
conditions. I also need a predefined mixing or merging criterion and
consistent time averaging.”

## 11. Close / questions for the guide

“I would appreciate guidance on whether the proposed operating point and
geometry are suitable, which published data should be used for validation,
and what compute resources are available for the refined mesh and
longer transient runs.”

## 12. References

“These are the two supplied papers used for the literature framing. The
project repository contains the calculation script and CSV, OpenFOAM
starter case, pilot record, and thesis source.”

## Likely questions and suggested answers

**Is the CFD project complete?**  
“The project setup, analytical baseline and solver-startup pilot are
complete, but validated CFD results are not. Mesh-quality, mesh
independence and validation work remain.”

**Why use a transient compressible solver?**  
“The flow is supersonic, so density and pressure variations and shock
structures matter. The chosen rhoCentralFoam setup is intended for
transient compressible flow, but its results still need verification.”

**Why is the pilot not a final result?**  
“The mesh failed quality checks and the run covered only 0.2 milliseconds.
That is not enough evidence for reliable flow-field comparisons.”

**What can you report now?**  
“The idealized design calculations, the proposed setup, the completed
startup test, and the diagnostic limitations. I will not report the
pilot contours as validated findings.”
