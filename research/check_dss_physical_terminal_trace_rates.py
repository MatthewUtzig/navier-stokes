"""Exact-rational algebra regression for DSS terminal trace rates.

No PDE, certificate, or numerical profile is tested.
"""
from fractions import Fraction as F

def main():
    count = 0
    for den in range(2, 13):
        for num in range(den+1, 3*den):
            p = F(num, den)
            alpha = (3-p)/(2*p)
            assert p*alpha == (3-p)/2
            assert p + (3-3*p)/2 == (3-p)/2
            assert (3-p) > 0 and (3*p-3) > 0
            # Derivative of r^(3-p)/(3-p) and -r^(3-3p)/(3p-3).
            assert (3-p)/(3-p) == 1
            assert -(3-3*p)/(3*p-3) == 1
            count += 5
    assert (3-F(2))/(2*2) == F(1,4)
    for q in [F(3), F(4), F(6), F(9), F(100)]:
        assert (3/q-1)/2 + (1-3/q)/2 == 0
        count += 1
    assert F(-1,2)+F(1,2)==0  # q=infinity
    assert F(3,2)-F(3,2)==0  # weak-L3 measure scaling cubed
    # Normalized log-angle cell measure, arbitrary nonnegative amplitudes.
    # Verify threshold mass argument for many rational toy distributions.
    for i in range(1, 15):
        for j in range(1, 15):
            vals = [F(i, 7), F(j, 11), F(1,5)]
            weights = [F(1,6), F(1,3), F(1,2)]
            J = sum(w*a*a for w,a in zip(weights, vals))
            A = max(vals)
            b2 = J/2  # total normalized cell measure = 1
            mu = sum(w for w,a in zip(weights, vals) if a*a >= b2)
            assert mu >= J/(2*A*A)
            count += 1
    # annular Jacobian: with outer r0=1/8 and exp(-h)=1/2,
    # the minimum r^3 over the annulus equals r0^3 exp(-3h).
    r0, emh = F(1,8), F(1,2)
    assert (r0*emh)**3 == r0**3*emh**3
    # toy radial D=-1/r inside r=1, D=0 outside; divide out 4pi.
    # The physical squared L2 error scales as sqrt(tau).
    for L in [F(1,2),F(1,3),F(1,5),F(2,7)]:
        tau = L*L
        assert tau/L == L  # exact integral of r^2*(1/r)^2 on (0,L)
        count += 1
    print(f"PASS: {count+4} exact-rational checks; algebra only")

if __name__ == "__main__":
    main()
