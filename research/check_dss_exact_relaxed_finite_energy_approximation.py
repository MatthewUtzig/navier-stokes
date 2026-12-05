"""Exact-rational checks for relaxed DSS tail optimization; no PDE test."""
from fractions import Fraction as F

def main():
    n=0
    for q in (4,6):
        for m in (F(1,3),F(2),F(7,2)):
            for i in range(1,10):
                c=m*F(i,10)
                b=m-c
                lam=q*b**(q-1)/(2*c)
                assert q*b**(q-1)==2*lam*c
                opt=b**q+lam*c*c
                for j in range(-5,21):
                    x=m*F(j,10)
                    assert abs(m-x)**q+lam*x*x>=opt
                    n+=1
                n+=1
            for i in range(1,9):
                c1=m*F(i,10)
                c2=m*F(i+1,10)
                l1=q*(m-c1)**(q-1)/(2*c1)
                l2=q*(m-c2)**(q-1)/(2*c2)
                e1,e2=c1*c1,c2*c2
                j1,j2=(m-c1)**q,(m-c2)**q
                assert l1>l2>0
                assert -l1*(e2-e1)<=j2-j1<=-l2*(e2-e1)
                n+=2
    for q in (F(10,3),F(4),F(5),F(6),F(20),None):
        iq=F(0) if q is None else 1/q
        assert (2-6*iq)/2+3*iq-1==0
        n+=1
    for m in (F(0),F(1,4),F(2),F(7,2)):
        for delta in (F(1,5),F(1),F(5)):
            c=max(F(0),m-delta)
            assert abs(m-c)<=delta
            for i in range(-10,21):
                z=F(i,5)
                if abs(m-z)<=delta:
                    assert z*z>=c*c
                    n+=1
            n+=1
    print(f"PASS: {n} exact-rational checks; relaxed scalar algebra only")

if __name__=="__main__":
    main()
