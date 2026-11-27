#!/usr/bin/env python3
"""
Photometric & Operational Regimes Demo
Companion script for:
  - "Seeing Without Illuminating: A Photometric and Operational Approach to
     Olbers' Paradox and the Existence of Night"
     https://doi.org/10.5281/zenodo.24214154
  - "Voir sans éclairer : une approche photométrique et opérationnelle du
     paradoxe d'Olbers et de l'existence de la nuit"
     https://doi.org/10.5281/zenodo.24574815

Author: Martin Nguetsop (ORCID: 0009-0005-1253-3829)
License: CC BY 4.0
"""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class OperationalThresholds:
    """Order-of-magnitude operational thresholds at the observer's location."""
    # Point-source detection threshold (e.g., dark-adapted human eye ~ 1e-9 lx,
    # corresponding roughly to magnitude +6 star).
    phi_vis_lux: float = 1.0e-9

    # Perceptible environmental illumination threshold on a diffuse surface
    # (e.g., dim twilight / bright moonlight ~ 1e-2 to 1e-1 lx needed to discern
    # shapes and contrasts by reflected light).
    phi_ill_lux: float = 5.0e-2


def point_illuminance_lux(luminous_intensity_cd: float, distance_m: float) -> float:
    """Compute local illuminance E = I / d^2 (in lux) from a discrete source."""
    if distance_m <= 0:
        raise ValueError("Distance must be strictly positive.")
    return luminous_intensity_cd / (distance_m ** 2)


def classify_regime(
    received_flux_lux: float,
    thresholds: OperationalThresholds = OperationalThresholds(),
) -> str:
    """Classify local luminous state relative to operational thresholds."""
    if received_flux_lux < thresholds.phi_vis_lux:
        return "Regime 0: Undetectable (below Phi_vis)"
    if received_flux_lux < thresholds.phi_ill_lux:
        return "Regime 1: Point-visible WITHOUT illuminating (Phi_vis <= Phi < Phi_ill)"
    return "Regime 2: Environmentally illuminating (Phi >= Phi_ill)"


def reflected_luminance_cd_m2(
    illuminance_lux: float,
    surface_albedo: float = 0.2,
) -> float:
    """
    Estimate Lambertian reflected luminance L = (rho * E) / pi (cd/m^2)
    from an environmental surface of albedo rho.
    """
    return (surface_albedo * illuminance_lux) / math.pi


def run_scenarios() -> None:
    thresholds = OperationalThresholds()

    scenarios = [
        # (Label, Luminous intensity in candela, Distance in meters)
        ("Distant faint star (beyond naked-eye limit)", 1.0e29, 3.0e19),
        ("Bright night star (e.g., Vega-like at ~25 ly)", 1.5e28, 2.36e17),
        ("Single candle at 100 m in a dark courtyard", 1.0, 100.0),
        ("Single candle at 2 m in a dark courtyard", 1.0, 2.0),
        ("Full Moon (equivalent local illuminance)", 0.25, 1.0),
    ]

    print("=" * 84)
    print("PHOTOMETRIC & OPERATIONAL REGIMES DEMO (Seeing Without Illuminating)")
    print(f"Thresholds: Phi_vis = {thresholds.phi_vis_lux:.1e} lx | "
          f"Phi_ill = {thresholds.phi_ill_lux:.1e} lx")
    print("=" * 84)

    for label, intensity_cd, distance_m in scenarios:
        e_lux = point_illuminance_lux(intensity_cd, distance_m)
        l_refl = reflected_luminance_cd_m2(e_lux)
        regime = classify_regime(e_lux, thresholds)
        print(f"\nScenario : {label}")
        print(f"  Received local flux : {e_lux:.3e} lx")
        print(f"  Reflected luminance : {l_refl:.3e} cd/m^2 (albedo = 0.20)")
        print(f"  Operational state   : {regime}")

    # Open Question 1 illustration: N discrete non-illuminating sources
    print("\n" + "-" * 84)
    print("OPEN QUESTION 1 ILLUSTRATION: Cumulative effect of N discrete sources")
    print("-" * 84)
    single_star_lux = 1.0e-8  # Visible point source, non-illuminating individually
    n_required = math.ceil(thresholds.phi_ill_lux / single_star_lux)
    print(f"Single source flux      : {single_star_lux:.1e} lx -> {classify_regime(single_star_lux, thresholds)}")
    print(f"Sources needed for Phi_ill ({thresholds.phi_ill_lux:.1e} lx) under linear sum : {n_required:,}")
    print(f"Combined flux (N={n_required:,}) : {n_required * single_star_lux:.3e} lx -> "
          f"{classify_regime(n_required * single_star_lux, thresholds)}")


if __name__ == "__main__":
    run_scenarios()
