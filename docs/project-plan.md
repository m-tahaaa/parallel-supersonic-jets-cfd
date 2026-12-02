# Project plan and methodology

## Research objective

Quantify how changing the centre-to-centre spacing of two identical parallel round supersonic jets affects near-field flow development. Keep nozzle geometry, inlet/total conditions, ambient conditions, numerical method, mesh strategy, and post-processing locations consistent across the spacing cases.

### Research question

How does nozzle spacing, expressed as centreline distance divided by exit diameter (S/D), influence shock-cell structure, pressure and velocity distributions, and jet merging/mixing?

### Objectives

1. Establish and document a reproducible single-nozzle compressible-flow baseline.
2. Verify mesh sensitivity and compare the baseline against suitable published evidence.
3. Simulate twin jets at S/D = 2, 3, and 4, changing spacing as the controlled variable.
4. Compare Mach number, static pressure, axial velocity, and a clearly defined jet-interaction or mixing measure.

## Provisional operating point

These are working assumptions derived from the supplied project brief, not prescribed experimental data:

- Air, ideal gas, gamma = 1.4 and gas constant R = 287 J/(kg K).
- Circular converging-diverging nozzles; exit Mach number 1.5 and exit diameter D = 20 mm.
- Stagnation temperature T0 = 300 K and ambient static pressure p_inf = 101325 Pa absolute.
- If the nozzle is ideally expanded to ambient pressure, isentropic relations imply p0/p_inf about 3.67, or p0 about 372 kPa absolute. The calculator reports the relation used.
- S/D = 2, 3, and 4, measured between nozzle centre axes.
- The starter geometry uses a 30-degree converging half-angle, 15-degree diverging half-angle, 15 mm inlet radius, and 2 mm throat land. These contour details were not specified in the brief and are provisional choices.

Review these assumptions with the supervisor. Specify whether the experiment is ideally expanded, underexpanded, or overexpanded before fixing the pressure ratio. Report all pressures as absolute or gauge consistently.

## Staged workflow and exit checks

### Stage 1 — Fundamentals and literature review

Review compressible nozzle flow, expansion fans and shock cells, turbulent round jets, and parallel twin-jet interaction. Keep a source table with geometry, Mach number, pressure ratio, Reynolds number (when available), numerical/experimental method, and quantities suitable for comparison.

**Exit check:** research question and operating-point table are approved; each planned validation quantity has an identifiable source.

### Stage 2 — CAD and domain

Create one circular CD nozzle and an external domain large enough that outlet and far-field boundaries do not contaminate the near field. Duplicate the nozzle for the twin case. Use named patches for nozzle walls, inlets or stagnation plenum, ambient/far field, and outlet as appropriate to the chosen geometry and solver.

**Exit check:** dimensions, axes, S/D measurement, symmetry choices, and patch names are documented. Do not use a planar 2D model as a substitute for the final round-jet physics.

### Stage 3 — Mesh

Use a mesh that resolves nozzle-wall boundary layers according to the selected turbulence treatment and resolves the lip, shear layers, and shock-cell region. Check mesh quality and perform at least coarse, medium, and fine comparisons. Refinement must be systematic and the comparison quantity must be stated in advance.

**Exit check:** mesh quality is acceptable for the selected OpenFOAM solver; cell count and refinement ratios are recorded; the quantity used for mesh-sensitivity assessment is reported.

### Stage 4 — Single-nozzle verification and validation

Start with a single nozzle and a short pilot. Check solver startup, thermophysical consistency, Courant number, mass flow, residual history, and stable time-step behavior. Inspect Mach, pressure, temperature, and velocity fields. Compare a measurable profile or shock-cell quantity with a relevant published reference under comparable conditions.

**Exit check:** numerical behavior is stable and physically interpretable; mesh sensitivity is understood; differences from reference data are explained rather than hidden.

### Stage 5 — Twin-nozzle spacing study

Run S/D = 2, 3, and 4 with the verified setup. Change only nozzle spacing. Use the same physical domain extent, mesh policy, boundary conditions, numerical schemes, turbulence model, time-step/Courant target, and sampling period. If the geometry requires a different mesh, document the change and compare resolution near each jet.

**Exit check:** each run has a complete log entry, adequate developed sampling interval, and comparable output data.

### Stage 6 — Post-processing and reporting

Create consistent center-plane and cross-plane plots. Extract axial profiles on each jet centreline and in the inter-jet region. Report mean and, for transient quantities, fluctuation statistics over a stated sampling interval. Define the merging criterion before using a “merging location”; do not infer it from a contour alone.

**Core outputs:** Mach contours, static-pressure contours, axial-velocity contours, centreline profiles, inter-jet profiles, mesh-sensitivity plot, validation comparison, and a spacing comparison table.

## Numerical model decisions to record

The starter case targets OpenFOAM v1912 `rhoCentralFoam` because it is a transient compressible shock-capturing solver. Confirm that the solver exists in your installed distribution and follow that distribution's field names, thermophysical setup, and tutorial conventions. The initial turbulence model is k-omega SST with an assumed 5% inlet turbulence intensity; justify the model and wall resolution. Do not copy dictionary settings across OpenFOAM versions without checking them. State whether reported values are instantaneous, time-averaged, or RMS.

## Compute plan for a normal laptop

Use short, low-cell-count pilot runs to test the setup, not to claim final accuracy. Estimate memory and wall time from the pilot before scaling up. Prioritize a verified single-nozzle case, then one twin-jet mesh and spacing case, then the remaining spacing values. Reduce unnecessary write frequency and monitor disk usage. If the production mesh does not fit memory or runtime limits, move production runs to a college workstation rather than silently under-resolving the final physics.

## Reproducibility

For every run, preserve the geometry version, mesh-generation inputs, OpenFOAM distribution/version, solver, dictionaries, start/end time, mesh cell count, hardware, and post-processing scripts. Use `docs/run-log-template.csv`. Keep raw solver output separate from figures and derived data. No result should be presented as validated without a stated comparison and uncertainty/limitations discussion.