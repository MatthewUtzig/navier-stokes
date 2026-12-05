"""Exact algebra checks for the two-sided critical L3 transfer theorem."""
from fractions import Fraction as F

def main():
    n=0
    for p in [F(13,4),F(7,2),F(4),F(5),F(6),F(8),F(12),None]:
        inv=1/p if p is not None else F(0)
        a=1-3*inv
        assert a>0
        for j in [1,2,3]:
            weight=F(3-j)/(1-j*inv)
            radial=3-weight
            assert radial>0
            assert radial*(1-j*inv)==j*a
            n+=2
        theta=2*a/(1+2*a)
        q=3/(1+2*a)
        assert theta/2+(1-theta)*inv==F(1,3)
        assert 3*theta==2*a*q
        assert 3*(1-theta)==q
        assert q*(1+2*a)/3==1
        assert 2*a/4==a/2
        n+=5
        # Constant-amplitude field on a volume m:
        # norm2 = amplitude*m^(1/2); normp = amplitude*m^(1/p).
        # The outer interpolation is exact after multiplying exponents.
        assert 3*theta+q==3
        assert 3*theta/2+q*inv==1
        n+=2
    # Scalar cubic comparison in all relative-size regimes.
    for i in range(0,26):
        for j in range(0,26):
            a,b=F(i,7),F(j,11)
            debt=3*a*a*b+3*a*b*b+b**3
            assert (a+b)**3-a**3==debt
            assert abs(abs(a-b)**3-a**3)<=debt
            n+=2
    print(f"PASS: {n} exact rational algebra checks")

if __name__=="__main__":
    main()
