# Flow Dynamics and Jet-Jet Interaction in Parallel Supersonic Jets

A staged final-year CFD project studying how spacing between two parallel, circular supersonic jets affects shock-cell structure, pressure, velocity, and mixing. It includes a three-dimensional OpenFOAM pilot case and analytical checks for the proposed operating point.

## Project question

How does the centre-to-centre spacing of two otherwise identical, parallel supersonic jets affect their near-field flow development and interaction?

## Starting point

The values below are a **provisional baseline**, not measurements or validated simulation results. Confirm them with your supervisor and record any changes before creating the final geometry.

| Quantity | Baseline |
| --- | --- |
| Fluid | Air; ideal-gas properties, gamma = 1.4, R = 287 J/(kg K) |
| Nozzles | Two identical circular converging-diverging nozzles |
| Exit Mach number | 1.5 |
| Exit diameter | 20 mm |
| Nozzle spacing | 2D, 3D, and 4D centre-to-centre (D is exit diameter) |
| Total temperature | 300 K provisional stagnation condition |
| Ambient pressure | 101325 Pa absolute |
| Solver | `rhoCentralFoam` (case dictionaries target OpenFOAM v1912) |
| Main model | 3D compressible, transient RANS with k-omega SST |

For an ideally expanded, isentropic nozzle at Mach 1.5, `scripts/ideal_nozzle.py` calculates the exit state, throat estimate, Reynolds number, mass flow, and momentum thrust. The baseline predicts an exit velocity of 432.49 m/s, mass flow of 0.23185 kg/s per jet, and ideal stagnation pressure of 371.97 kPa absolute. The spacing matrix is saved in [`results/ideal-baseline-spacing.csv`](results/ideal-baseline-spacing.csv), and the equations and limitations are documented in [`docs/calculations.md`](docs/calculations.md).

**These are analytical design calculations, not CFD flow-field results.** They assume a calorically perfect gas and an isentropic, ideally expanded nozzle; they do not predict shock-cell patterns, turbulent mixing, or jet merging.

## Work plan

1. **Learn and define:** review compressible-flow and twin-jet literature; freeze the operating conditions and measurable outputs.
2. **Build one nozzle:** create the nozzle and far-field domain in CAD; document dimensions and boundary patches.
3. **Mesh and verify:** refine the throat, nozzle walls, exit, shear layers, and shock region. Compare at least three mesh levels using consistent quantities.
4. **Validate one jet:** run a single-nozzle case first; check mass balance, residuals, Courant number, expected expansion/shock pattern, and published reference data.
5. **Run twin jets:** use the same domain and conditions for 2D, 3D, and 4D spacing. Change spacing only.
6. **Analyse and report:** extract centreline and inter-jet profiles; compare shock cells, pressure, Mach, velocity, and a stated mixing metric.

See [`docs/project-plan.md`](docs/project-plan.md), [`docs/run-matrix.csv`](docs/run-matrix.csv), and [`cases/README.md`](cases/README.md) before launching simulations.
The generated 3D case and its assumptions are in [`cases/twin-jet/README.md`](cases/twin-jet/README.md).
The one-time S/D = 2 startup run and its limitations are recorded in [`docs/cfd-pilot-record.md`](docs/cfd-pilot-record.md).

## Laptop-friendly strategy

- Generate and run only S/D = 2 first; check setup and resource use before attempting the other spacings.
- Keep geometry, mesh extent, and output frequency modest during setup; benchmark wall time before each production run.
- The included mesh is a coarse pilot and currently has a mesh-quality failure; do not treat it as a production mesh.
- Record mesh cell counts and hardware. A full transient 3D study may exceed a typical laptop's memory or runtime; use a university workstation if pilot timings indicate that risk.

## Repository contents

- `docs/project-plan.md` — scope, staged methodology, and completion checks.
- `docs/calculations.md` — equations, calculated baseline, and assumptions.
- `docs/run-matrix.csv` — planned baseline and spacing cases.
- `docs/run-log-template.csv` — reproducibility record for each run.
- `cases/README.md` — case index.
- `cases/twin-jet/` — Gmsh geometry, v1912 dictionaries, and one-spacing-at-a-time run script.
- `report/` — LaTeX thesis draft, bibliography, and compile instructions. The draft separates analytical calculations from the unvalidated CFD pilot and has placeholders for verified contour figures.
- `report/twin-jet-project-presentation.pptx` — 12-slide project presentation for a supervisor review, with a matching speaking guide at `report/presentation-speaker-notes.md`. The deck clearly labels the pilot as unvalidated.
- `report/create_presentation.py` — script to regenerate the PowerPoint with Python and `python-pptx`.
- `results/ideal-baseline-spacing.csv` — calculated inputs and bulk quantities for S/D = 2, 3, and 4.
- `scripts/ideal_nozzle.py` — standard-library calculator for ideal isentropic nozzle estimates.
- `tests/test_ideal_nozzle.py` — focused tests for the calculator.

The analytical table is not a CFD flow-field result. The OpenFOAM pilot case is provided, but no validated twin-jet findings are claimed; its mesh-quality warning and short run duration must be resolved before quantitative interpretation.

## Calculator and tests

Requires Python 3. Run:

```sh
python3 scripts/ideal_nozzle.py --mach 1.5 --exit-diameter-mm 20
python3 scripts/ideal_nozzle.py --csv results/ideal-baseline-spacing.csv
python3 -m unittest discover -s tests
```

## References and evidence

Keep a bibliography of peer-reviewed twin-jet experiments and numerical studies in the final report. Record the exact source, configuration, and quantities used for validation; do not treat visually similar contours as sufficient validation.