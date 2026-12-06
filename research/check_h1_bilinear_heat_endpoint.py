from fractions import Fraction as F

# Hölder: L^6 times L^2 -> L^(3/2).
assert F(1, 6) + F(1, 2) == F(2, 3)
assert F(1, 1) / F(2, 3) == F(3, 2)

# Heat estimate L^p -> W^{1,2}: m/2 + d/2(1/p - 1/q).
d, m = F(3), F(1)
p_inv, q_inv = F(2, 3), F(1, 2)
alpha_grad = m / 2 + d / 2 * (p_inv - q_inv)
assert alpha_grad == F(3, 4)
assert alpha_grad < 1
time_gain_grad = 1 - alpha_grad
assert time_gain_grad == F(1, 4)
assert 1 / time_gain_grad == 4

# Heat estimate L^(3/2) -> L^2, no derivative.
alpha_l2 = d / 2 * (p_inv - q_inv)
assert alpha_l2 == F(1, 4)
assert alpha_l2 < 1
time_gain_l2 = 1 - alpha_l2
assert time_gain_l2 == F(3, 4)
assert 1 / time_gain_l2 == F(4, 3)

print({
    "source_space": "L^(3/2)",
    "target_gradient_space": "L^2",
    "gradient_heat_singularity": str(alpha_grad),
    "gradient_time_gain": str(time_gain_grad),
    "velocity_heat_singularity": str(alpha_l2),
    "velocity_time_gain": str(time_gain_l2),
    "status": "PASS",
})
