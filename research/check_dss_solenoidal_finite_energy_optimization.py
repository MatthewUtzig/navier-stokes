"""Exact rational finite-dimensional solenoidal analogues, not PDE tests."""
from fractions import Fraction as F

def proj(x):
    mean=sum(x)/3
    return tuple(a-mean for a in x)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def main():
    n=0
    for i in range(-4,5):
        for j in range(-4,5):
            x=(F(i,3),F(j,5),F(2,7))
            y=proj(x)
            assert sum(y)==0 and proj(y)==y
            assert dot(y,y)<=dot(x,x)
            n+=2
    # Choose a solenoidal residual and construct the corresponding
    # stationary minimizer of the penalized objective in the toy plane.
    for q in (4,6):
        for a in ((F(1),F(2),F(-3)),(F(1,3),F(2,5),-F(1,3)-F(2,5))):
            for lam in (F(1,2),F(2),F(7,3)):
                p=proj(tuple(x**(q-1) for x in a))
                v=tuple(q*x/(2*lam) for x in p)
                U=tuple(x+y for x,y in zip(a,v))
                e=dot(v,v)
                J=sum(x**q for x in a)
                assert sum(v)==sum(U)==0 and e>0
                assert tuple(2*lam*x for x in v)==tuple(q*x for x in p)
                n+=2
                for i in range(-5,6):
                    for j in range(-5,6):
                        d=(F(i,4),F(j,4),-F(i+j,4))
                        w=tuple(x+y for x,y in zip(v,d))
                        e2=dot(w,w)
                        J2=sum((x-y)**q for x,y in zip(U,w))
                        assert J2+lam*e2>=J+lam*e
                        if d!=(0,0,0):
                            assert J2+lam*e2>J+lam*e
                        if e2<=e:
                            assert J2>=J
                        n+=1+(d!=(0,0,0))+(e2<=e)
    for q in (F(10,3),F(4),F(6),F(100)):
        assert (2-6/q)/2+3/q-1==0
        n+=1
    print(f"PASS: {n} exact-rational projection/variational checks; toy algebra only")

if __name__=="__main__":
    main()
