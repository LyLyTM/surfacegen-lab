"""Exact-Fraction audit of the SurfaceGen abstract (arXiv:2612.46196).

Abstract-only audit: every reported number below is taken from the
abstract of Yanghan Zhou, Weijian Hu, Xiaolong Qian, Yao Gao, Kaiwei
Wang (submitted 29 Dec 2026). No original ray-tracing experiment is
reproduced; the functions only recompute what the reported aggregates
do and do not imply, using exact rational arithmetic. Toy assumptions
(Airy-disk comparison, binomial standard errors) are labelled as such.
"""

from fractions import Fraction

RMS_REDUCTION = Fraction(239, 1000)     # median RMS spot radius -23.9%
MEDIAN_RMS_UM = Fraction(1012, 100)     # 10.12 um median RMS spot radius
VALID_HALF_SIGMA = (Fraction(27, 100), Fraction(73, 100))   # history -> SurfaceGen
VALID_ONE_SIGMA = (Fraction(2, 100), Fraction(35, 100))     # history -> SurfaceGen
TRACK_CUT = Fraction(20, 100)           # 20% shorter total track length
VALIDITY_SHORT_TRACK = Fraction(85, 100)
TEST_SPECS = 100
SUCCESS_RATE = Fraction(96, 100)


def rms_ratio():
    """SurfaceGen median RMS as a fraction of the history-only median."""
    return 1 - RMS_REDUCTION


def implied_history_median_um():
    """History-only median IF 10.12 um is the same median that fell 23.9%.

    The abstract does not state that the 23.9% comparison and the
    100-specification 10.12 um median share a test set, so this is a
    conditional implication, not a reported number.
    """
    return MEDIAN_RMS_UM / rms_ratio()


def continuation_gain(pair):
    """(absolute pp gain, relative multiple, failure-rate cut) for a pair."""
    before, after = pair
    return after - before, after / before, (after - before) / (1 - before)


def sigma_retention(pair_low, pair_high):
    """Share of the 0.5-sigma valid rate kept at 1.0 sigma, per method."""
    return pair_high[0] / pair_low[0], pair_high[1] / pair_low[1]


def success_counts():
    """(successes, failures) behind 96% over 100 specifications."""
    successes = SUCCESS_RATE * TEST_SPECS
    assert successes.denominator == 1
    return int(successes), TEST_SPECS - int(successes)


def binomial_se_squared(p, n):
    """Toy binomial variance of a rate: p(1-p)/n (specs assumed iid)."""
    return p * (1 - p) / n


def airy_radius_um(wavelength_um, f_number):
    """Toy diffraction scale 1.22 * lambda * F/#, exact Fraction."""
    return Fraction(122, 100) * wavelength_um * f_number


def median_over_airy(wavelength_um, f_number):
    """How many Airy radii the 10.12 um median RMS spot spans (toy)."""
    return MEDIAN_RMS_UM / airy_radius_um(wavelength_um, f_number)


def validity_elasticity_toy(baseline_validity):
    """pp of validity lost per 1% of track cut, for an assumed baseline.

    The abstract gives 85% validity after a 20% cut but no full-length
    validity on the same metric, so the baseline must be assumed.
    """
    return (baseline_validity - VALIDITY_SHORT_TRACK) / (TRACK_CUT * 100)
