#!/usr/bin/env python3
"""Exact-rational Fourier-resolvent checks for periodic coefficient ODEs."""
from fractions import Fraction as Q

ZERO = (Q(0), Q(0))

def cdiv(a, b):
    ar, ai = a
    br, bi = b
    den = br * br + bi * bi
    if den == 0:
        raise ZeroDivisionError
    return ((ar * br + ai * bi) / den, (ai * br - ar * bi) / den)

def cmul(a, b):
    ar, ai = a
    br, bi = b
    return (ar * br - ai * bi, ar * bi + ai * br)

def solve_periodic(lam, omega, forcing):
    """Return the periodic solution with resonant mean gauge c_0=0."""
    result = {}
    for n, f_n in forcing.items():
        denom = (lam, Q(n) * omega)
        if denom == ZERO:
            if f_n != ZERO:
                raise ValueError("resonant zero mode has nonzero forcing mean")
            result[n] = ZERO
        else:
            result[n] = cdiv(f_n, denom)
    return result

def main():
    omega = Q(3, 2)
    lam = Q(2, 3)
    forcing = {
        0: (Q(5, 7), Q(0)),
        1: (Q(2, 5), Q(3, 7)),
        -1: (Q(2, 5), Q(-3, 7)),
        2: (Q(-1, 4), Q(2, 9)),
        -2: (Q(-1, 4), Q(-2, 9)),
        3: (Q(1, 6), Q(-1, 8)),
        -3: (Q(1, 6), Q(1, 8)),
    }
    coeff = solve_periodic(lam, omega, forcing)
    for n, f_n in forcing.items():
        assert cmul((lam, Q(n) * omega), coeff[n]) == f_n
    for n in (1, 2, 3):
        assert coeff[-n] == (coeff[n][0], -coeff[n][1])
    for n in forcing:
        den2 = lam * lam + (Q(n) * omega) ** 2
        assert den2 >= lam * lam
    assert any(coeff[n] != ZERO for n in forcing if n != 0)

    resonant = {
        1: (Q(2, 3), Q(1, 5)),
        -1: (Q(2, 3), Q(-1, 5)),
    }
    resonant_solution = solve_periodic(Q(0), omega, resonant)
    for n, f_n in resonant.items():
        assert cmul((Q(0), Q(n) * omega), resonant_solution[n]) == f_n
    assert resonant_solution[1] != ZERO

    try:
        solve_periodic(Q(0), omega, {0: (Q(1, 10), Q(0))})
    except ValueError:
        pass
    else:
        raise AssertionError("nonzero resonant mean must obstruct periodicity")

    zero_mean_gauge = solve_periodic(Q(0), omega, {0: ZERO, 1: (Q(1), Q(0))})
    assert zero_mean_gauge[0] == ZERO

    print("PASS: exact nonresonant Fourier resolvent and conjugate symmetry")
    print("PASS: nonconstant periodic forcing gives nonconstant periodic response")
    print("PASS: resonant nonzero modes invert and zero-mean compatibility is enforced")
    print("PASS: nonresonant H^r multiplier bound |lambda+i*n*omega|^-1 <= |lambda|^-1")

if __name__ == "__main__":
    main()
