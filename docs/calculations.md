# Baseline flow calculations

This note records the reproducible preliminary calculations used to set up the CFD cases. The calculation script is `scripts/ideal_nozzle.py`; the generated spacing matrix is `results/ideal-baseline-spacing.csv`.

## Assumed inputs

| Input | Value |
| --- | ---: |
| Design exit Mach number, M | 1.5 |
| Exit diameter, D | 0.020 m |
| Specific-heat ratio, gamma | 1.4 |
| Specific gas constant for air, R | 287 J/(kg K) |
| Stagnation temperature, T0 | 300 K |
| Ambient and ideally expanded exit pressure, p_e = p_inf | 101325 Pa absolute |
| Dynamic viscosity model | Sutherland law: mu_ref = 1.716e-5 Pa s at T_ref = 273.15 K; S = 110.4 K |

These are the project's provisional assumptions, not measured operating conditions. Changing the back pressure changes the pressure ratio and shock structure. Confirm the operating point before treating this as the final design.

## Equations

For a calorically perfect gas and isentropic flow:

```text
T0 / Te = 1 + (gamma - 1) M^2 / 2
p0 / pe = (T0 / Te) ^ (gamma / (gamma - 1))
Ae / At = (1 / M) * [2 / (gamma + 1) * (1 + (gamma - 1) M^2 / 2)] ^ ((gamma + 1) / (2 (gamma - 1)))
rho_e = pe / (R Te)
a_e = sqrt(gamma R Te)
U_e = M a_e
Ae = pi D^2 / 4
mdot = rho_e U_e Ae
Re_D = rho_e U_e D / mu_e
F = mdot U_e + (pe - p_inf) Ae
```

The exit is assumed ideally expanded, so `pe = p_inf` and pressure thrust is zero. The exit viscosity is calculated from Sutherland's law. The throat diameter is estimated from `Dt = D / sqrt(Ae/At)`.

## Calculated baseline

| Quantity | Calculated value |
| --- | ---: |
| Exit/static temperature, Te | 206.897 K |
| Exit/static pressure, pe | 101.325 kPa absolute |
| Stagnation pressure, p0 | 371.967 kPa absolute |
| Gauge stagnation pressure relative to ambient | 270.642 kPa |
| Exit density, rho_e | 1.70640 kg/m^3 |
| Exit speed of sound, a_e | 288.325 m/s |
| Exit velocity, U_e | 432.487 m/s |
| Exit area, Ae | 3.14159e-4 m^2 |
| Exit-to-throat area ratio, Ae/At | 1.17617 |
| Estimated throat diameter, Dt | 18.4415 mm |
| Exit dynamic viscosity, mu_e | 1.36742e-5 Pa s |
| Reynolds number based on exit diameter, Re_D | 1.07940e6 |
| Mass flow per jet | 0.231848 kg/s |
| Ideal momentum thrust per jet | 100.271 N |

For two identical, independent inlets, the ideal total mass flow is 0.463697 kg/s. The ideal total momentum thrust is 200.543 N. Interaction does not change the prescribed inlet mass flow in this estimate; the downstream flow field must be solved to quantify interaction.

## Spacing calculations

Spacing is centre-to-centre. For `D = 20 mm`, `S = (S/D) D`:

| Case | S/D | Centre spacing |
| --- | ---: | ---: |
| twin-S2 | 2 | 40 mm |
| twin-S3 | 3 | 60 mm |
| twin-S4 | 4 | 80 mm |

## Interpretation and limits

These equations calculate nozzle design and inlet quantities. They are useful for checking CFD boundary conditions and mass-flow balance, but they are **not a numerical solution of the Navier-Stokes equations**. They do not provide Mach/pressure contours, shock-cell locations, mixing rates, turbulence statistics, or the jet-merging location.

The area ratio does not uniquely define a converging-diverging nozzle contour or length. Boundary-layer displacement, viscous losses, turbulence, and nonuniform exit profiles are also omitted. The final CFD result requires an explicit nozzle/domain geometry, a solver-version-compatible case, a checked mesh, mesh-sensitivity assessment, and validation against an appropriate reference. Do not present this analytical table as CFD or experimental data.
