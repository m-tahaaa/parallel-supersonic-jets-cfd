#!/usr/bin/env python3
"""Estimate ideal isentropic nozzle ratios for a calorically perfect gas."""

import argparse
import math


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


def _validate(mach: float, gamma: float) -> None:
    if not math.isfinite(mach) or mach < 1.0:
        raise ValueError("Mach number must be finite and at least 1 for this calculator")
    if not math.isfinite(gamma) or gamma <= 1.0:
        raise ValueError("gamma must be finite and greater than 1")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mach", type=float, default=1.5, help="design exit Mach number")
    parser.add_argument("--gamma", type=float, default=1.4, help="specific-heat ratio")
    parser.add_argument(
        "--exit-diameter-mm", type=float, default=20.0,
        help="optional circular nozzle exit diameter in millimetres",
    )
    args = parser.parse_args()

    try:
        ratio = area_ratio(args.mach, args.gamma)
        pressure_ratio = stagnation_to_static_pressure_ratio(args.mach, args.gamma)
        temperature_ratio = stagnation_to_static_temperature_ratio(args.mach, args.gamma)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Design Mach number:              {args.mach:.4f}")
    print(f"Specific-heat ratio, gamma:      {args.gamma:.4f}")
    print(f"Exit/throat area ratio, Ae/At:   {ratio:.6f}")
    print(f"Stagnation/static pressure, p0/p:{pressure_ratio:.6f}")
    print(f"Stagnation/static temperature, T0/T:{temperature_ratio:.6f}")

    if args.exit_diameter_mm <= 0.0 or not math.isfinite(args.exit_diameter_mm):
        parser.error("exit diameter must be finite and greater than zero")
    throat_diameter = args.exit_diameter_mm / math.sqrt(ratio)
    print(f"Exit diameter:                   {args.exit_diameter_mm:.4f} mm")
    print(f"Ideal throat diameter:           {throat_diameter:.4f} mm")
    print("Assumption: one-dimensional, isentropic, calorically perfect gas.")
    print("These are design estimates, not CFD results or validation evidence.")


if __name__ == "__main__":
    main()
