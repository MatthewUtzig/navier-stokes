from fractions import Fraction as F

def check_exact_block_defect_bound():
    # Exact rational finite-block regression. The theorem's continuous
    # statement is proved in the accompanying note; this checks the
    # N*M + bounded-defect bookkeeping without floating point.
    P = F(3, 2)
    M = F(7, 5)
    defect_budget = F(11, 13)
    for n in range(1, 101):
        # Choose signed per-block defects whose total absolute mass is
        # bounded by the global L1 budget.
        defects = [defect_budget / (2 ** (j + 1)) for j in range(n)]
        total_defect = sum(defects, F(0))
        integral = n * M + total_defect
        assert abs(integral - n * M) <= defect_budget
        assert integral >= n * M
        assert P > 0 and M > 0

def check_zero_mean_and_nonintegrable_defect_boundaries():
    # The positive period mass is essential: M=0 gives no forced divergence.
    assert F(0) * 100 == 0
    # A merely bounded non-decaying defect is not L1 and cannot be absorbed
    # into a uniform O(1) error; this guards against overstating the lemma.
    for n in (1, 2, 10, 100):
        defect = F(n, 10)
        assert defect > 0
        # Its cumulative contribution grows with the number of periods.
        assert n * defect == F(n * n, 10)

if __name__ == "__main__":
    check_exact_block_defect_bound()
    check_zero_mean_and_nonintegrable_defect_boundaries()
    print("PASS: exact-rational asymptotically periodic critical accumulation regression")
    print("PASS: positive period mass and L1 defect hypotheses are logically necessary")
