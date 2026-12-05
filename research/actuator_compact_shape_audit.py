#!/usr/bin/env python3
"""Exact rational period-norm receipts for explicit compact actuator shapes."""
from fractions import Fraction as F


def clean(p):
    return {k: F(v) for k,v in p.items() if v}


def add(*ps):
    out = {}
    for p in ps:
        for k,v in p.items():
            out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(p, a):
    return clean({k: a*v for k,v in p.items()})


def mul(p, q):
    out = {}
    for i,a in p.items():
        for j,b in q.items():
            out[i+j] = out.get(i+j, F(0)) + a*b
    return clean(out)


def derivative(p):
    return {k-1: k*v for k,v in p.items() if k}


def power(p, n):
    out = {0:F(1)}
    for _ in range(n):
        out = mul(out,p)
    return out


def integral(p, a, b):
    return sum((v*(b**(k+1)-a**(k+1))/F(k+1) for k,v in p.items()), F(0))


def square_int(p, a, b, weight=None):
    q = mul(p,p)
    return integral(q if weight is None else mul(q,weight),a,b)


def orbit(m, i, j):
    """Original labels for the reflected real harmonic pair."""
    if type(m) is not int or m <= 0 or type(i) is not int or type(j) is not int:
        raise ValueError("invalid integer harmonic")
    k, ell = 2*j-i, m*i
    return k, ell, frozenset({(i,j),(-i,j-i)})


def exact_norms(m, i, j, a, b, c):
    """Return exact L2 and spatial-gradient period energies divided by pi.

    a,b bound r^2, c bounds |z|. The potential is r^2*A(r^2)*B(z)
    times cos(2*pi*k*time)*cos(ell*theta), in the axial direction.
    A and B are C2 polynomial bumps, so the curl is C1.
    """
    k,ell,labels = orbit(m,i,j)
    if any(type(v) not in (int,F) for v in (a,b,c)):
        raise ValueError("bounds must be exact integers or Fractions")
    a,b,c = F(a),F(b),F(c)
    if not 0 < a < b or not c > 0:
        raise ValueError("invalid support bounds")
    s = {1:F(1)}
    A = power(mul({1:F(1),0:-a},{1:F(-1),0:b}),3)
    B = mul({1:F(1)},power({0:c*c,2:F(-1)},3))
    R = scale(A,-ell)
    T = scale(add(A,mul(s,derivative(A))),-2)
    # div b = (2R+2sR'-ell*T) B cos(k*time) sin(ell*theta).
    if add(scale(add(R,mul(s,derivative(R))),2),scale(T,-ell)):
        raise AssertionError("divergence polynomial identity failed")
    RB = add(R,scale(mul(s,derivative(R)),2))
    TB = add(T,scale(mul(s,derivative(T)),2))
    angular_r = add(scale(R,ell),scale(T,-1))
    angular_theta = add(R,scale(T,-ell))
    Z0 = square_int(B,-c,c)
    Z1 = square_int(derivative(B),-c,c)
    # Integral of time cosine squared, and angle sine/cosine squared / pi.
    time = F(1) if k == 0 else F(1,2)
    sine = F(0) if ell == 0 else F(1)
    cosine = F(2) if ell == 0 else F(1)
    e = time*Z0/F(2)*(sine*square_int(R,a,b,s)+cosine*square_int(T,a,b,s))
    g = time/F(2)*(
        sine*(Z0*(square_int(RB,a,b)+square_int(angular_theta,a,b))
              +Z1*square_int(R,a,b,s))
        +cosine*(Z0*(square_int(TB,a,b)+square_int(angular_r,a,b))
                 +Z1*square_int(T,a,b,s)))
    # Independent cylindrical curl energy; compact div-free fields satisfy G=||curl b||_2^2.
    curl_z = add(scale(add(T,mul(s,derivative(T))),2),scale(R,-ell))
    curl_energy = time/F(2)*(Z1*(sine*square_int(R,a,b,s)
                                  +cosine*square_int(T,a,b,s))
                              +cosine*Z0*square_int(curl_z,a,b))
    if g != curl_energy:
        raise AssertionError("gradient-curl energy identity failed")
    if not e > 0 or not g > 0:
        raise AssertionError("nonzero energy invariant failed")
    return {"time_harmonic":k,"azimuth_harmonic":ell,"original_labels":labels,
            "support_radius_squared":b+c*c,
            "energy_over_pi":e,"gradient_energy_over_pi":g,
            "curl_energy_over_pi":curl_energy}
