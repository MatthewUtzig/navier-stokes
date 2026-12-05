from fractions import Fraction as F


def observable_defect_bound(a, K, eps):
    if a < 1 or K < 0 or eps < 0:
        raise ValueError("require a>=1 and K,eps>=0")
    return a * (K + eps) ** (a - 1) * eps


def block_error_bound(a, K, period_root, E):
    if a < 1 or K < 0 or period_root <= 0 or E < 0:
        raise ValueError("invalid blockwise profile-error parameters")
    return a * (K * period_root + E) ** (a - 1) * E


def check_power_observable_bound():
    for a in range(1, 6):
        for K in (F(0), F(1), F(3)):
            for eps in (F(0), F(1, 4), F(1), F(2)):
                for i in range(11):
                    y = K * F(i, 10)
                    for j in range(11):
                        x0 = max(F(0), y - eps)
                        x = x0 + (y + eps - x0) * F(j, 10)
                        assert abs(x**a - y**a) <= observable_defect_bound(a, K, eps)


def check_harmonic_block_defect_is_sublinear():
    # d_n = 1/(n+1) is not summable, but its Cesaro mean tends to zero.
    def harmonic_sum(n):
        return sum((F(1, j + 1) for j in range(n)), F(0))

    h10, h100, h1000 = (harmonic_sum(n) for n in (10, 100, 1000))
    assert h10 < h100 < h1000
    assert h100 / 100 < h10 / 10
    assert h1000 / 1000 < h100 / 100
    assert h1000 / 1000 < F(1, 100)


def check_positive_period_mass_accumulation():
    mass = F(7, 5)
    for n in (10, 100, 1000):
        defect = sum((F(1, j + 1) for j in range(n)), F(0))
        accumulated = n * mass + defect
        assert accumulated > n * mass
        assert accumulated / n - mass == defect / n
    assert (F(7, 5) * 1000 + sum((F(1, j + 1) for j in range(1000)), F(0))) / 1000 > mass


def check_spiky_blockwise_convergence_without_uniform_convergence():
    # P=1, a=2, V=1. On block n, e=n^2 on measure n^-6.
    # Its L2 norm is 1/n although its L-infinity norm grows like n^2.
    for n in range(1, 101):
        amplitude = F(n * n)
        measure = F(1, n**6)
        E = amplitude / F(n**3)
        assert E == F(1, n)
        actual_observable_defect = ((1 + amplitude) ** 2 - 1) * measure
        bound = block_error_bound(F(2), F(1), F(1), E)
        assert actual_observable_defect <= bound
        assert amplitude == n * n


def check_polynomial_block_error_rates():
    a, K, period_root, C = F(2), F(3), F(1), F(1, 2)

    def partial_sum(beta, N):
        return sum((block_error_bound(a, K, period_root, C / (1 + n) ** beta)
                    for n in range(N)), F(0))

    e1_20, e1_200 = partial_sum(F(1), 20), partial_sum(F(1), 200)
    assert e1_20 < e1_200
    assert e1_200 / 200 < e1_20 / 20

    e2_200 = partial_sum(F(2), 200)
    prefactor = a * (K * period_root + C) ** (a - 1) * C
    assert e2_200 <= prefactor * 2  # sum (1+n)^-2 <= 2


def check_invalid_inputs():
    for args in ((F(0), F(1), F(1)), (F(2), F(-1), F(1)),
                 (F(2), F(1), F(-1))):
        try:
            observable_defect_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid power-bound inputs were accepted")

    try:
        block_error_bound(F(2), F(1), F(0), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive period root was accepted")


if __name__ == "__main__":
    check_power_observable_bound()
    check_harmonic_block_defect_is_sublinear()
    check_positive_period_mass_accumulation()
    check_spiky_blockwise_convergence_without_uniform_convergence()
    check_polynomial_block_error_rates()
    check_invalid_inputs()
    print("PASS: exact-rational power-observable defect bound")
    print("PASS: nonsummable harmonic block defect has vanishing Cesaro mean")
    print("PASS: positive periodic mass gives asymptotic linear accumulation")
    print("PASS: blockwise L2 convergence tolerates growing temporal spikes")
    print("PASS: algebraic block-error rates and invalid-input rejection")
