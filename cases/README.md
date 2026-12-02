# OpenFOAM cases

The CFD case dictionaries and meshes are intentionally not fabricated yet: OpenFOAM syntax and thermophysical setup differ across distributions, and the CAD boundary-patch layout has not been supplied. Add cases here after recording the installed OpenFOAM distribution/version and finalizing the geometry and boundary conditions.

## Recommended case sequence

1. `single-nozzle/` — baseline nozzle case, mesh inputs, solver dictionaries, and a case-specific README.
2. `twin-S2/`, `twin-S3/`, `twin-S4/` — spacing variants derived from the verified baseline; clearly identify the one parameter changed.

## Before first solve

- Record the exact OpenFOAM distribution and version; confirm `rhoCentralFoam` availability and use its matching tutorial/documentation.
- Confirm the nozzle is designed for the selected pressure ratio; document stagnation and ambient pressure as absolute values.
- Verify patch names in the mesh match all field and boundary-condition files.
- Check thermophysical properties, units, initial conditions, numerical schemes, turbulence model, and solver settings against the installed version.
- Run mesh checks and a short pilot; inspect Courant number, residuals, mass balance, and fields before production.
- Keep generated meshes and large time directories out of Git unless there is a specific reason to version them. Preserve compact inputs and a reproducible mesh-generation procedure.

Do not label a case validated until its mesh sensitivity and comparison with appropriate reference evidence are documented.