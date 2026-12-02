# S/D = 2 CFD pilot record

The starter case was executed once with OpenFOAM v1912 `rhoCentralFoam` on a 171,569-cell mesh. The transient reached 0.0002 s and completed; the one-process solver runtime was about 568 s. `foamToVTK` successfully exported the final fields for inspection.

This is a startup test, not a result suitable for engineering conclusions:

- `checkMesh` reported 310 under-determined cells and failed the cell-determinant check.
- The run covers only 0.2 ms and does not establish a statistically developed jet.
- A Delaunay meshing trial increased the mesh to 196,992 cells but still left 315 under-determined cells; the smaller HXT mesh remains the starter default.
- No S/D = 3 or S/D = 4 runs, mesh-independence study, or validation against published data have been completed.

The run confirms that the v1912 case can execute and export fields, but its flow field must not be used as a validated project finding. The generated mesh, time directories, solver log, and VTK output are intentionally not committed; reproduce them with `cases/twin-jet/Allrun`.
