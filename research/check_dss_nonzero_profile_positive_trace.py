"""Exact algebra checks for the DSS nonzero-profile point-singularity sequence.

This checks the similarity exponents and an exact orthogonal monodromy sample.
It does not verify a profile, PDE solution, or the zero-trace energy theorem.
"""
from fractions import Fraction as F


def exact(value):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise ValueError("exact integer or Fraction required")
    return F(value)


def phase(s0, period, n):
    s0, period = exact(s0), exact(period)
    if period <= 0 or type(n) is not int or n < 0:
        raise ValueError("positive period and nonnegative integer iterate required")
    return s0 + n * period


def amplitude_log_exponent(s0, period, n):
    return phase(s0, period, n) / 2


def spatial_scale_log_exponent(s0, period, n):
    return -phase(s0, period, n) / 2


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def norm_squared(vector):
    return sum(value * value for value in vector)


def check_phase_amplification():
    s0, period = F(3, 7), F(5, 4)
    for n in range(1, 20):
        sn = phase(s0, period, n)
        assert sn > phase(s0, period, n - 1)
        assert amplitude_log_exponent(s0, period, n) - amplitude_log_exponent(
            s0, period, n - 1
        ) == period / 2
        assert spatial_scale_log_exponent(s0, period, n) - spatial_scale_log_exponent(
            s0, period, n - 1
        ) == -period / 2
        assert amplitude_log_exponent(s0, period, n) > 0


def check_orthogonal_monodromy():
    q = (
        (F(0), F(-1), F(0)),
        (F(1), F(0), F(0)),
        (F(0), F(0), F(1)),
    )
    vector = (F(2), F(-3), F(5))
    expected = norm_squared(vector)
    current = vector
    for _ in range(12):
        current = matvec(q, current)
        assert norm_squared(current) == expected


def check_invalid_inputs_fail_closed():
    for args in ((0, 0, 1), (0, F(1), -1), (0.0, F(1), 1)):
        try:
            phase(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid DSS sequence accepted: {args}")


def main():
    check_phase_amplification()
    check_orthogonal_monodromy()
    check_invalid_inputs_fail_closed()
    print("PASS: each DSS period multiplies pointwise amplitude by exp(P/2)")
    print("PASS: orthogonal monodromy preserves the nonzero profile magnitude")
    print("PASS: invalid period/iterate inputs fail closed")
    print("LIMIT: profile existence, profile PDE, and zero-trace energy hypotheses remain external")


if __name__ == "__main__":
    main()
