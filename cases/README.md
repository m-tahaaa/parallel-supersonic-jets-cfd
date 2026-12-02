# OpenFOAM cases

- [`twin-jet/`](twin-jet/README.md) contains the v1912 3D conical-nozzle pilot, Gmsh geometry, solver dictionaries, and an `Allrun` script for S/D = 2, 3, and 4.

Generated meshes and solver time directories are excluded from Git. Run one spacing at a time and inspect the mesh and solver logs. The supplied case is a setup pilot, not a validated result; perform mesh-sensitivity and reference-validation studies before using its fields in the final report.