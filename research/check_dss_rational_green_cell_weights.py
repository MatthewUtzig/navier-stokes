"""Rational positive cyclic Green-weight construction and regression."""
from fractions import Fraction as Q
from itertools import product

def rational(x):
    if type(x) not in (int,Q): raise ValueError("exact rational input required")
    return Q(x)

def exp_bracket(x,m):
    x=rational(x)
    if type(m) is not int or not 1<=m<=128 or abs(x)>=m:
        raise ValueError("need bounded integer m>|x|")
    return (1+x/m)**m, (1-x/m)**(-m)

def cell(a,h,m):
    a,h=rational(a),rational(h)
    if h<=0 or type(m) is not int or not 1<=m<=128:
        raise ValueError("invalid cell")
    x=-2*a*h
    if x>=m: raise ValueError("need m>x")
    q=1/(1-x/m)
    p=q**m
    H=h if q==1 else h*(1+q)*(p-1)/(2*m*(q-1))
    return p,H

def endpoints(P,H):
    P,H=tuple(map(rational,P)),tuple(map(rational,H))
    n=len(P)
    if not 1<=n<=128 or len(H)!=n or min(P)<=0 or min(H)<=0:
        raise ValueError("positive factors required")
    F=[Q(0)]; A=[Q(1)]
    for p,h in zip(P,H):
        F.append(p*F[-1]+h); A.append(p*A[-1])
    T=[Q(0)]*(n+1); C=Q(1)
    for i in range(n-1,-1,-1):
        T[i]=T[i+1]+H[i]*C; C*=P[i]
    return [f+a*t for f,a,t in zip(F,A,T)]

def direct(P,H,i):
    prod=Q(1); total=Q(0); n=len(P)
    for k in range(1,n+1):
        j=(i-k)%n
        total+=prod*H[j]; prod*=P[j]
    return total

def enclosure(cells,m=16):
    cells=[tuple(map(rational,c)) for c in cells]
    if not 1<=len(cells)<=128:
        raise ValueError("invalid cell count")
    if any(not lo<=hi or h<=0 for h,lo,hi in cells):
        raise ValueError("invalid damping bounds")
    pairs=[cell(lo,h,m) for h,lo,hi in cells]
    P,H=zip(*pairs)
    J=endpoints(P,H)
    lo=sum(h*a for h,a,b in cells); hi=sum(h*b for h,a,b in cells)
    return (exp_bracket(-hi,m)[0],exp_bracket(-lo,m)[1]),[max(x,y) for x,y in zip(J,J[1:])]

def main():
    assert exp_bracket(0,8)==(Q(1),Q(1))
    try: exp_bracket(0.5,8)
    except ValueError: pass
    else: raise AssertionError("floating input accepted")
    assert enclosure([(Q(1),Q(0),Q(0)),(Q(2),Q(0),Q(0))])==((Q(1),Q(1)),[Q(3),Q(3)])
    interval,J=enclosure([(Q(1),Q(-1,2),Q(-1,2)),(Q(1),Q(1,2),Q(1,2))])
    assert interval==(Q(1),Q(1)) and all(j>0 for j in J)
    n=0
    for x in (Q(-3),Q(-1,2),Q(0),Q(1,2),Q(3)):
        lo,hi=exp_bracket(x,8)
        assert 0<lo<=hi
        p,h=cell(-x/2,Q(1),8)
        q=(1-x/8)**(-1)
        assert h==sum(q**k+q**(k+1) for k in range(8))/16
        assert p==hi
        n+=1
    for size in range(1,5):
        for vals in product((Q(1,2),Q(1),Q(2)),repeat=size):
            H=tuple(Q(i+1,3) for i in range(size))
            result=endpoints(vals,H)
            assert result[0]==result[-1]
            for i,j in enumerate(result):
                assert j==direct(vals,H,i)>0
                n+=1
    print(f"PASS {n} exact rational fixtures and zero/mixed damping examples")
if __name__=="__main__": main()
