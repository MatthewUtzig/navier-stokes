#!/usr/bin/env python3
"""Exact-rational checks for the field-level strain-second-moment obstruction.

Checks the explicit periodic seed by finite Fourier algebra and verifies the
time-concentration exponents. It does not verify the cutoff asymptotic or the
full Navier-Stokes profile PDE.
"""
from collections import defaultdict
from fractions import Fraction as F

ZERO = (F(0), F(0))


def z_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def z_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def z_scale(a, c):
    return (a[0] * c, a[1] * c)


def z_i_k(a, k):
    return (-a[1] * k, a[0] * k)


def clean(field):
    return {k: v for k, v in field.items() if v != ZERO}


def add(a, b):
    out = defaultdict(lambda: ZERO)
    for k, v in a.items():
        out[k] = z_add(out[k], v)
    for k, v in b.items():
        out[k] = z_add(out[k], v)
    return clean(out)


def scale(field, c):
    return clean({k: z_scale(v, c) for k, v in field.items()})


def derivative(field, axis):
    return clean({k: z_i_k(v, k[axis]) for k, v in field.items()})


def multiply(a, b):
    out = defaultdict(lambda: ZERO)
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[j] + kb[j] for j in range(3))
            out[k] = z_add(out[k], z_mul(va, vb))
    return clean(out)


def cos_mode(k, amplitude):
    kn = tuple(-v for v in k)
    coefficient = (F(amplitude, 2), F(0))
    return {k: coefficient, kn: coefficient}


def sin_mode(k, amplitude):
    kn = tuple(-v for v in k)
    return {
        k: (F(0), -F(amplitude, 2)),
        kn: (F(0), F(amplitude, 2)),
    }


def sum_modes(*terms):
    out = {}
    for term in terms:
        out = add(out, term)
    return out


def zero_mode(field):
    return field.get((0, 0, 0), ZERO)


def value_at_origin(field):
    value = ZERO
    for coefficient in field.values():
        value = z_add(value, coefficient)
    assert value[1] == 0
    return value[0]


def real_zero(field):
    value = zero_mode(field)
    assert value[1] == 0
    return value[0]


def main():
    # U is the explicit real, mean-zero, divergence-free trigonometric seed.
    U = [
        sum_modes(cos_mode((0, 1, 0), 2),
                  cos_mode((1, 1, 0), 2)),
        sum_modes(sin_mode((1, 0, 0), -1),
                  cos_mode((1, 1, 0), -2)),
        sum_modes(sin_mode((1, 0, 0), 2),
                  cos_mode((0, 1, 0), -2),
                  cos_mode((1, 1, 0), -2)),
    ]

    # A periodic vector potential P with curl(P) = U.
    potential = [
        sum_modes(sin_mode((0, 1, 0), 2),
                  sin_mode((1, 1, 0), 1)),
        sum_modes(cos_mode((1, 0, 0), -2),
                  sin_mode((1, 1, 0), -1)),
        sum_modes(cos_mode((1, 0, 0), -1),
                  sin_mode((0, 1, 0), 2),
                  sin_mode((1, 1, 0), 2)),
    ]

    grad = [[derivative(U[i], j) for j in range(3)]
            for i in range(3)]
    divergence = add(add(grad[0][0], grad[1][1]), grad[2][2])
    assert divergence == {}

    curl_potential = [
        add(derivative(potential[2], 1),
            scale(derivative(potential[1], 2), F(-1))),
        add(derivative(potential[0], 2),
            scale(derivative(potential[2], 0), F(-1))),
        add(derivative(potential[1], 0),
            scale(derivative(potential[0], 1), F(-1))),
    ]
    assert all(add(curl_potential[i], scale(U[i], F(-1))) == {}
               for i in range(3))

    omega = [
        add(grad[2][1], scale(grad[1][2], F(-1))),
        add(grad[0][2], scale(grad[2][0], F(-1))),
        add(grad[1][0], scale(grad[0][1], F(-1))),
    ]
    strain = [
        [scale(add(grad[i][j], grad[j][i]), F(1, 2))
         for j in range(3)]
        for i in range(3)
    ]

    # Zero Fourier modes equal spatial averages on the 2pi-periodic torus.
    B_average = sum(real_zero(multiply(w, w)) for w in omega)
    A_average = sum(
        real_zero(multiply(derivative(omega[i], j),
                           derivative(omega[i], j)))
        for i in range(3) for j in range(3)
    )
    C_average = sum(
        real_zero(multiply(multiply(omega[i], strain[i][j]), omega[j]))
        for i in range(3) for j in range(3)
    )
    assert B_average == F(37, 2)
    assert A_average == F(61, 2)
    assert C_average == F(3)

    # At the origin, |Omega|^2=5 and S has eigenvalues 0, +/-sqrt(5)/2.
    S0 = [[value_at_origin(strain[i][j]) for j in range(3)]
          for i in range(3)]
    omega0 = [value_at_origin(w) for w in omega]
    assert S0 == [
        [F(0), F(-1, 2), F(1)],
        [F(-1, 2), F(0), F(0)],
        [F(1), F(0), F(0)],
    ]
    assert omega0 == [F(0), F(-2), F(-1)]
    omega_sq = sum(v * v for v in omega0)
    trace_s_sq = sum(S0[i][j] * S0[j][i]
                     for i in range(3) for j in range(3))
    determinant_s = (
        S0[0][0] * (S0[1][1] * S0[2][2] - S0[1][2] * S0[2][1])
        - S0[0][1] * (S0[1][0] * S0[2][2] - S0[1][2] * S0[2][0])
        + S0[0][2] * (S0[1][0] * S0[2][1] - S0[1][1] * S0[2][0])
    )
    assert omega_sq == 5
    assert trace_s_sq == F(5, 2)
    assert determinant_s == 0
    lambda_max_sq = trace_s_sq / 2
    assert lambda_max_sq == F(5, 4)
    assert omega_sq * lambda_max_sq == F(25, 4) > 0

    # Smooth pulse width n^-2, amplitude n:
    # the q-th pulse contribution scales as n^(q-2).
    width_power = F(-2)
    assert F(3, 2) + width_power == F(-1, 2)  # m_(3/2) stays bounded
    assert F(2) + width_power == F(0)         # second moment stays O(1)
    assert F(3) + width_power == F(1)         # third moment diverges ~ n

    # Exact-rational check of the amplitude ODE's time-local enstrophy identity.
    alpha = F(5, 7)
    beta = F(3, 4)
    a = F(7, 5)
    lam2 = F(11, 6)
    lam32 = F(13, 9)
    B_L = F(5, 4)
    A_L = F(2, 3)
    C_L = alpha * B_L
    nu = beta * B_L / A_L
    a_prime = alpha * a * a * lam32 - beta * a * lam2 - a / 4
    left = a**3 * C_L * lam32
    right = nu * a * a * A_L * lam2 + a * a * B_L / 4 + a * a_prime * B_L
    assert left == right

    print("seed averages: B =", B_average,
          "A =", A_average, "C =", C_average)
    print("origin strain eigenvalue squared:", lambda_max_sq)
    print("pulse exponents: q=3/2 -> -1/2; q=2 -> 0; q=3 -> 1")
    print("PASS: exact Fourier seed and temporal concentration exponents")


if __name__ == "__main__":
    main()
