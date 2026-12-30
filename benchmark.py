"""Print the SurfaceGen abstract audit tables (exact Fraction)."""

from fractions import Fraction

from surfacegen_lab import (
    MEDIAN_RMS_UM,
    SUCCESS_RATE,
    TEST_SPECS,
    VALID_HALF_SIGMA,
    VALID_ONE_SIGMA,
    airy_radius_um,
    binomial_se_squared,
    continuation_gain,
    implied_history_median_um,
    median_over_airy,
    rms_ratio,
    sigma_retention,
    success_counts,
    validity_elasticity_toy,
)


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== Median RMS spot radius ==")
print(f"reduction 23.9% -> ratio {rms_ratio()} = {float(rms_ratio()):.3f}")
print(f"reported median {float(MEDIAN_RMS_UM):.2f} um over {TEST_SPECS} specs")
print(f"implied history-only median (same-set assumption): "
      f"{implied_history_median_um()} um = {float(implied_history_median_um()):.3f} um")
print(f"implied absolute saving: "
      f"{float(implied_history_median_um() - MEDIAN_RMS_UM):.3f} um")

print("\n== Valid continuation under curvature perturbation ==")
for label, pair in (("0.5 sigma", VALID_HALF_SIGMA), ("1.0 sigma", VALID_ONE_SIGMA)):
    gain, multiple, failure_cut = continuation_gain(pair)
    print(f"{label}: {pct(pair[0])} -> {pct(pair[1])}  "
          f"gain {float(gain) * 100:.0f} pp, {float(multiple):.2f}x, "
          f"failure cut {pct(failure_cut)}, still invalid {pct(1 - pair[1])}")
hist_ret, surf_ret = sigma_retention(VALID_HALF_SIGMA, VALID_ONE_SIGMA)
print(f"doubling sigma, valid-rate retention: history {pct(hist_ret)}, "
      f"SurfaceGen {pct(surf_ret)}")
print(f"absolute pp lost when sigma doubles: history "
      f"{float(VALID_HALF_SIGMA[0] - VALID_ONE_SIGMA[0]) * 100:.0f}, SurfaceGen "
      f"{float(VALID_HALF_SIGMA[1] - VALID_ONE_SIGMA[1]) * 100:.0f}")

print("\n== Success over 100 specifications ==")
ok, bad = success_counts()
print(f"{ok} successes, {bad} failures; toy binomial SE "
      f"{float(binomial_se_squared(SUCCESS_RATE, TEST_SPECS)) ** 0.5 * 100:.2f} pp")

print("\n== 20% shorter track, 85% validity: assumed-baseline elasticity ==")
for baseline in (Fraction(85, 100), Fraction(96, 100), Fraction(1)):
    print(f"baseline {pct(baseline)}: "
          f"{float(validity_elasticity_toy(baseline)) * 100:.2f} pp lost per 1% cut")

print("\n== 10.12 um vs toy Airy radius (lambda = 0.55 um) ==")
for f_number in (2, 4, 8):
    print(f"F/{f_number}: Airy radius {float(airy_radius_um(Fraction(55, 100), f_number)):.3f} um, "
          f"median/Airy = {float(median_over_airy(Fraction(55, 100), f_number)):.2f}x")
