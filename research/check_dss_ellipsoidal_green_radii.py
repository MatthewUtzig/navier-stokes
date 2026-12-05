"""Exact synthetic arithmetic for the ellipsoidal periodic Green radii gate."""
from fractions import Fraction as Q


def scalar_gram_upper(a):
    a=Q(a)
    if a<=0:
        raise ValueError("positive damping required in this fixture")
    r=1/(1+a)  # exp(-a) <= 1/(1+a)
    return (1+r)/(2*a*(1-r))


def gate(e,b,g,r):
    e,b,g,r=map(Q,(e,b,g,r))
    if min(e,b,g)<0 or r<=0:
        raise ValueError("invalid gate inputs")
    return e+b*r+g*r*r<=r and b+2*g*r<1


def normalized_kernel_gate(b,e0,e2,q0,t):
    b,e0,e2,q0,t=map(Q,(b,e0,e2,q0,t))
    if min(b,e0,e2,q0)<0 or t<=0:
        raise ValueError("invalid kernel bounds")
    q=q0+e0*t
    return q<1 and b+e2<=1-q


def check():
    assert scalar_gram_upper(Q(1,4))==18
    assert scalar_gram_upper(4)==Q(3,16)
    assert 18 < 5**2 and Q(3,16)<Q(1,2)**2
    # Exact gain of BT and bilinear Q(Tx,Ty) in separating fixture.
    e,b,g,r=Q(1,16),Q(1,2),Q(1,4),Q(1,4)
    assert e+b*r+g*r*r==Q(13,64)
    assert b+2*g*r==Q(5,8)
    assert gate(e,b,g,r)
    assert not gate(e,4,g,r)
    assert not gate(0,Q(1,2),1,Q(1,4)) # contraction equality
    assert not gate(1,0,0,Q(1,2)) # ball not preserved
    assert normalized_kernel_gate(Q(1,2),Q(1,16),Q(1,8),Q(1,16),2)
    assert not normalized_kernel_gate(0,Q(1,2),0,0,2)
    assert not normalized_kernel_gate(1,0,Q(1,16),0,1)
    assert normalized_kernel_gate(1,0,0,0,1) # envelope equality allowed
    print("PASS: exact directional Green and radii separating fixtures")


if __name__=="__main__":
    check()
