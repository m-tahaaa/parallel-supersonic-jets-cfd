#!/usr/bin/env python3
"""Calculate ideal-gas nozzle exit conditions for the project baseline."""

import argparse
import csv
import math
from pathlib import Path


def area_ratio(mach: float, gamma: float = 1.4) -> float:
    """Return A/A* for a supersonic or sonic Mach number."""
    _validate(mach, gamma)
    term = (2.0 / (gamma + 1.0)) * (
        1.0 + ((gamma - 1.0) / 2.0) * mach**2
    )
    return (term ** ((gamma + 1.0) / (2.0 * (gamma - 1.0)))) / mach


def stagnation_to_static_pressure_ratio(mach: float, gamma: float = 1.4) -> float:
    """Return p0/p for isentropic flow."""
    _validate(mach, gamma)
    return (1.0 + ((gamma - 1.0) / 2.0) * mach**2) ** (
        gamma / (gamma - 1.0)
    )


def stagnation_to_static_temperature_ratio(mach: float, gamma: float = 1.4) -> float:
    """Return T0/T for isentropic flow."""
    _validate(mach, gamma)
    return 1.0 + ((gamma - 1.0) / 2.0) * mach**2


def calculate_operating_point(
    mach: float = 1.5,
    exit_diameter_m: float = 0.02,
    ambient_pressure_pa: float = 101325.0,
    stagnation_temperature_k: float = 300.0,
    gamma: float = 1.4,
    gas_constant: float = 287.0,
    sutherland_reference_viscosity: float = 1.716e-5,
    sutherland_reference_temperature: float = 273.15,
    sutherland_constant: float = 110.4,
) -> dict[str, float]:
    """Calculate an ideally expanded, isentropic exit state and bulk quantities."""
    _validate(mach, gamma)
    if not math.isfinite(exit_diameter_m) or exit_diameter_m <= 0.0:
        raise ValueError("exit diameter must be finite and greater than zero")
    if not math.isfinite(ambient_pressure_pa) or ambient_pressure_pa <= 0.0:
        raise ValueError("ambient pressure must be finite and greater than zero")
    if not math.isfinite(stagnation_temperature_k) or stagnation_temperature_k <= 0.0:
        raise ValueError("stagnation temperature must be finite and greater than zero")
    if not math.isfinite(gas_constant) or gas_constant <= 0.0:
        raise ValueError("gas constant must be finite and greater than zero")
    if (
        not math.isfinite(sutherland_reference_viscosity)
        or sutherland_reference_viscosity <= 0.0
        or not math.isfinite(sutherland_reference_temperature)
        or sutherland_reference_temperature <= 0.0
        or not math.isfinite(sutherland_constant)
        or sutherland_constant < 0.0
    ):
        raise ValueError("Sutherland-law constants must be finite and physically positive")

    pressure_ratio = stagnation_to_static_pressure_ratio(mach, gamma)
    temperature_ratio = stagnation_to_static_temperature_ratio(mach, gamma)
    nozzle_area_ratio = area_ratio(mach, gamma)
    exit_pressure = ambient_pressure_pa
    stagnation_pressure = pressure_ratio * exit_pressure
    exit_temperature = stagnation_temperature_k / temperature_ratio
    exit_density = exit_pressure / (gas_constant * exit_temperature)
    speed_of_sound = math.sqrt(gamma * gas_constant * exit_temperature)
    exit_velocity = mach * speed_of_sound
    exit_area = math.pi * exit_diameter_m**2 / 4.0
    throat_area = exit_area / nozzle_area_ratio
    throat_diameter = math.sqrt(4.0 * throat_area / math.pi)
    viscosity = (
        sutherland_reference_viscosity
        * (exit_temperature / sutherland_reference_temperature) ** 1.5
        * (sutherland_reference_temperature + sutherland_constant)
        / (exit_temperature + sutherland_constant)
    )
    mass_flow = exit_density * exit_velocity * exit_area
    reynolds_number = exit_density * exit_velocity * exit_diameter_m / viscosity
    pressure_thrust = (exit_pressure - ambient_pressure_pa) * exit_area
    thrust = mass_flow * exit_velocity + pressure_thrust

    return {
        "mach": mach,
        "gamma": gamma,
        "exit_diameter_m": exit_diameter_m,
        "ambient_pressure_pa": ambient_pressure_pa,
        "stagnation_pressure_pa": stagnation_pressure,
        "stagnation_temperature_k": stagnation_temperature_k,
        "exit_pressure_pa": exit_pressure,
        "exit_temperature_k": exit_temperature,
        "exit_density_kg_m3": exit_density,
        "speed_of_sound_m_s": speed_of_sound,
        "exit_velocity_m_s": exit_velocity,
        "exit_area_m2": exit_area,
        "area_ratio_exit_throat": nozzle_area_ratio,
        "throat_diameter_m": throat_diameter,
        "dynamic_viscosity_pa_s": viscosity,
        "reynolds_number_exit_diameter": reynolds_number,
        "mass_flow_per_jet_kg_s": mass_flow,
        "momentum_thrust_per_jet_n": thrust,
    }


def _validate(mach: float, gamma: float) -> None:
    if not math.isfinite(mach) or mach < 1.0:
        raise ValueError("Mach number must be finite and at least 1 for this calculator")
    if not math.isfinite(gamma) or gamma <= 1.0:
        raise ValueError("gamma must be finite and greater than 1")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--mach", type=float, default=1.5, help="design exit Mach number")
    parser.add_argument("--gamma", type=float, default=1.4, help="specific-heat ratio")
    parser.add_argument(
        "--exit-diameter-mm", type=float, default=20.0, help="circular exit diameter in mm"
    )
    parser.add_argument(
        "--ambient-pressure-pa", type=float, default=101325.0,
        help="ambient static pressure in Pa absolute",
    )
    parser.add_argument(
        "--stagnation-temperature-k", type=float, default=300.0,
        help="stagnation temperature in K",
    )
    parser.add_argument(
        "--spacing-ratios", type=float, nargs="+", default=[2.0, 3.0, 4.0],
        help="centre-to-centre nozzle spacings expressed as multiples of D",
    )
    parser.add_argument(
        "--csv", type=Path, help="optional path to write the calculated spacing matrix"
    )
    args = parser.parse_args()

    try:
        result = calculate_operating_point(
            mach=args.mach,
            exit_diameter_m=args.exit_diameter_mm / 1000.0,
            ambient_pressure_pa=args.ambient_pressure_pa,
            stagnation_temperature_k=args.stagnation_temperature_k,
            gamma=args.gamma,
        )
    except ValueError as exc:
        parser.error(str(exc))

    if any(not math.isfinite(ratio) or ratio <= 0.0 for ratio in args.spacing_ratios):
        parser.error("spacing ratios must be finite and greater than zero")

    for key, value in result.items():
        print(f"{key}: {value:.8g}")
    print("\nSpacing cases (centre-to-centre):")
    print("S/D, spacing_mm, total_mass_flow_kg_s")
    for ratio in args.spacing_ratios:
        spacing_mm = ratio * args.exit_diameter_mm
        print(f"{ratio:g}, {spacing_mm:.4f}, {2.0 * result['mass_flow_per_jet_kg_s']:.8g}")

    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with args.csv.open("w", newline="", encoding="utf-8") as output:
            writer = csv.DictWriter(
                output,
                fieldnames=[
                    "case_id",
                    "spacing_over_D",
                    "spacing_mm",
                    *result.keys(),
                    "total_mass_flow_kg_s",
                ],
            )
            writer.writeheader()
            for ratio in args.spacing_ratios:
                writer.writerow(
                    {
                        "case_id": f"twin-S{ratio:g}",
                        "spacing_over_D": ratio,
                        "spacing_mm": ratio * args.exit_diameter_mm,
                        **result,
                        "total_mass_flow_kg_s": 2.0 * result["mass_flow_per_jet_kg_s"],
                    }
                )
        print(f"\nWrote calculated matrix: {args.csv}")

    print(
        "\nAssumptions: perfect gas, isentropic nozzle, and ideally expanded exit "
        "(p_exit = p_ambient). Estimates are not a CFD flow-field solution."
    )


if __name__ == "__main__":
    main()
