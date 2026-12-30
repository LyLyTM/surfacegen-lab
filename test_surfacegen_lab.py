import unittest
from fractions import Fraction

from surfacegen_lab import (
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


class TestSurfaceGenAudit(unittest.TestCase):
    def test_rms_ratio(self):
        self.assertEqual(rms_ratio(), Fraction(761, 1000))

    def test_implied_history_median(self):
        # 10.12 / 0.761 = 10120/761 um, conditional on a shared test set.
        self.assertEqual(implied_history_median_um(), Fraction(10120, 761))

    def test_half_sigma_swaps_valid_and_invalid(self):
        # 27% -> 73% exactly exchanges the valid and invalid shares.
        before, after = VALID_HALF_SIGMA
        self.assertEqual(after, 1 - before)

    def test_half_sigma_gain(self):
        gain, multiple, failure_cut = continuation_gain(VALID_HALF_SIGMA)
        self.assertEqual(gain, Fraction(46, 100))
        self.assertEqual(multiple, Fraction(73, 27))
        self.assertEqual(failure_cut, Fraction(46, 73))

    def test_one_sigma_gain(self):
        gain, multiple, failure_cut = continuation_gain(VALID_ONE_SIGMA)
        self.assertEqual(gain, Fraction(33, 100))
        self.assertEqual(multiple, Fraction(35, 2))
        self.assertEqual(failure_cut, Fraction(33, 98))

    def test_one_sigma_still_majority_invalid(self):
        self.assertGreater(1 - VALID_ONE_SIGMA[1], Fraction(1, 2))

    def test_sigma_retention(self):
        history, surfacegen = sigma_retention(VALID_HALF_SIGMA, VALID_ONE_SIGMA)
        self.assertEqual(history, Fraction(2, 27))
        self.assertEqual(surfacegen, Fraction(35, 73))

    def test_pp_gain_shrinks_while_multiple_grows(self):
        gain_low, mult_low, _ = continuation_gain(VALID_HALF_SIGMA)
        gain_high, mult_high, _ = continuation_gain(VALID_ONE_SIGMA)
        self.assertLess(gain_high, gain_low)
        self.assertGreater(mult_high, mult_low)

    def test_success_counts(self):
        self.assertEqual(success_counts(), (96, 4))

    def test_binomial_variance(self):
        self.assertEqual(
            binomial_se_squared(Fraction(96, 100), 100), Fraction(96, 250000)
        )

    def test_airy_toy(self):
        lam = Fraction(55, 100)
        self.assertEqual(airy_radius_um(lam, 2), Fraction(671, 500))
        self.assertEqual(median_over_airy(lam, 2), Fraction(5060, 671))
        self.assertEqual(median_over_airy(lam, 8), Fraction(1265, 671))

    def test_validity_elasticity_needs_baseline(self):
        self.assertEqual(validity_elasticity_toy(Fraction(85, 100)), 0)
        self.assertEqual(
            validity_elasticity_toy(Fraction(1)), Fraction(15, 2000)
        )


if __name__ == "__main__":
    unittest.main()
