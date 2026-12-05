"""Exact algebra regression checks, not a PDE certificate."""
from fractions import Fraction as F

def score_power(lam, alpha):
    q = alpha.denominator
    return (lam-1)**q / lam**(q+2*alpha.numerator)

def main():
    n = 0
    for alpha in map(F, ["1/12","1/6","1/4","1/3","1/2","2/3","3/4","1"]):
        invp = (1-alpha)/3
        beta = F(1,2)-invp
        assert 3*beta == F(1,2)+alpha
        assert 2*(F(1,2)+alpha)-1 == 2*alpha
        assert 2*alpha/4 == alpha/2
        optimum = (1+2*alpha)/(2*alpha)
        assert (1+2*alpha)-2*alpha*optimum == 0
        best = score_power(optimum,alpha)
        for j in range(1,121):
            lam = 1+F(j,12)
            assert score_power(lam,alpha) <= best
            n += 1
        n += 4
    assert score_power(F(2),F(1,2)) == F(1,16)
    assert score_power(F(3,2),F(1)) == F(4,27)
    # p=6: write R=z^2 so all terms are rational. Set V^(1/3)=1.
    for a in range(1,9):
        c=F(a*a)
        for D in range(1,9):
            z=F(2*D,a)
            R=z*z
            assert (a*z-D)/R == c/(4*D)
            n+=1
    print(f"PASS: {n+2} exact rational algebra checks")

if __name__ == "__main__":
    main()
