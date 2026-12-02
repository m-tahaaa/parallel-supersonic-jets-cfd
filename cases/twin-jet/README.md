# Three-dimensional twin-jet pilot case

This is a low-resolution, transient OpenFOAM pilot for two circular converging-diverging nozzles. The geometry is generated in `geometry/twinJet.geo`; generated meshes and time directories are intentionally excluded from Git.

## Geometry and operating point

- Exit diameter: 20 mm; design exit Mach: 1.5.
- Ideal area ratio: Ae/At = 1.17617; throat diameter: 18.4415 mm.
- Diverging cone half-angle: 15 degrees; converging cone half-angle: 30 degrees.
- Inlet radius: 15 mm; throat land: 2 mm.
- The ideal expansion assumption sets the stagnation inlet to 371.967 kPa absolute and 300 K total temperature, with ambient pressure 101.325 kPa absolute.
- Jet centres are at y = +/- S/2 for S/D = 2, 3, or 4.
- The external domain extends 20D downstream, +/-5D laterally, and +/-4D vertically.

The 30-degree contraction angle, inlet radius, throat land, external-domain dimensions, and turbulence intensity are modelling assumptions added because the brief did not specify them. Review these with the project supervisor. The area ratio and exit state are ideal-gas design estimates; the simulated exit Mach and mass flow must be measured from each solution and may differ because the nozzle flow is viscous and turbulent.

## Model and boundaries

The case targets OpenFOAM v1912 `rhoCentralFoam`, ideal-gas air with Sutherland viscosity, and transient RANS using k-omega SST. The inlet turbulence estimate uses 5% intensity based on the ideal exit velocity and a length scale of 0.07D. The stagnation inlet uses total-pressure and total-temperature conditions; ambient and farfield patches are at ambient pressure. Nozzle walls are no-slip and adiabatic.

## Run a single spacing case

Install Gmsh and OpenFOAM v1912 (or adapt the dictionaries to your installed version), source the OpenFOAM environment, then run one case at a time from the repository root:

```sh
./cases/twin-jet/Allrun 2
./cases/twin-jet/Allrun 3
./cases/twin-jet/Allrun 4
```

Each run creates `cases/twin-jet/run-S2`, `run-S3`, or `run-S4`, containing the mesh, solver log, VTK export, and time directories. The latest fields are exported to ASCII VTK for inspection in ParaView. The script refuses to overwrite an existing run. Review `log.checkMesh`, `log.rhoCentralFoam`, and `log.foamToVTK`; a successful process exit does not by itself establish accuracy or convergence.

## Important limitations

This starter mesh is a coarse pilot intended to check the geometry, boundary conditions, and solver path on limited hardware. A local `checkMesh` run reports 310 under-determined tetrahedral cells and a failed determinant check, so the mesh needs further quality work before quantitative use. The current transient end time is only 0.2 ms; the S/D=2 pilot had reached only about 3D downstream of the exit at that time, not a statistically developed jet. The mesh does not resolve the nozzle boundary layer adequately, and no mesh-independence or literature-validation study has yet been completed.

Do not use these pilot fields as final report findings. For defensible results, eliminate all mesh-quality failures, run coarse/medium/fine meshes, extend the sampling time after startup transients, compare against an appropriate published reference, and check domain-size sensitivity. The RANS model cannot resolve all broadband turbulence or screech physics.
