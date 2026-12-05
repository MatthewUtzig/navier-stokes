"""Exact-rational checks for global DSS H1-tracking -> BKM transfer.

This module checks arithmetic consequences only. It does not certify a DSS
profile, its derivative bounds, its period, or the PDE tracking estimate.
"""

from fractions import Fraction
from math import isqrt


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def ceil_fraction(value: Fraction) -> int:
    require(value >= 0, "ceil_fraction requires a nonnegative value")
    return (value.numerator + value.denominator - 1) // value.denominator


def ceil_sqrt_fraction(value: Fraction) -> int:
    """Return an integer q with q >= sqrt(value), using integer arithmetic."""
    require(value >= 0, "square-root input must be nonnegative")
    integer_ceiling = ceil_fraction(value)
    candidate = isqrt(integer_ceiling)
    if candidate * candidate < integer_ceiling:
        candidate += 1
    require(Fraction(candidate * candidate) >= value, "square-root ceiling failed")
    return candidate


def log_lower_bound(value: Fraction, terms: int) -> Fraction:
    """Return a rational lower bound for log(value) via the positive atanh series."""
    x = Fraction(value)
    require(x > 1, "log_lower_bound requires value > 1")
    require(isinstance(terms, int) and terms >= 1, "terms must be a positive integer")
    z = (x - 1) / (x + 1)
    return 2 * sum(
        z ** (2 * j + 1) / (2 * j + 1)
        for j in range(terms)
    )


def complete_periods_lower_bound(
    log_window_lower: Fraction,
    period_upper: Fraction,
) -> int:
    """Guaranteed complete periods in an interval, independent of phase.

    For a period S and an interval of length L, every phase contains at least
    max(0, floor(L/S) - 1) complete period cells. With L >= L_lower and
    S <= S_upper, this returns max(0, floor(L_lower/S_upper) - 1).
    """
    window = Fraction(log_window_lower)
    period = Fraction(period_upper)
    require(window >= 0, "log-window lower bound must be nonnegative")
    require(period > 0, "period upper bound must be positive")
    ratio = window / period
    return max(0, ratio.numerator // ratio.denominator - 1)


def profile_mass_lower_from_peak(
    profile_vorticity_peak_lower: Fraction,
    time_derivative_upper: Fraction,
    period_lower: Fraction,
    gradient_decay_upper: Fraction,
) -> tuple[int, Fraction, Fraction]:
    """Produce R, a phase half-width, and A_R lower from profile bounds.

    Inputs:
      m: lower bound for max_s ||curl W(s)||_2;
      L: upper bound for sup_s ||partial_s curl W(s)||_2;
      S_min: lower bound for the DSS period S;
      C: upper bound in |grad W(s,y)| <= C*(1+|y|)^(-2).

    The vorticity tail estimate is
      ||curl W||_{L2(|y|>R)}^2 <= 8*pi*C^2/R.
    With pi < 22/7, the returned integer radius makes this tail norm <= m/4.
    Lipschitz continuity in s gives ||curl W(s)||_2 >= m/2 on a circular
    phase window of half-width min(m/(2L), S_min/2). On that window the
    core-ball norm is >= m/4, hence A_R >= m*half_width/2.
    """
    m = Fraction(profile_vorticity_peak_lower)
    derivative = Fraction(time_derivative_upper)
    period = Fraction(period_lower)
    decay = Fraction(gradient_decay_upper)
    require(m > 0, "profile vorticity peak lower bound must be positive")
    require(derivative >= 0, "time-derivative upper bound must be nonnegative")
    require(period > 0, "period lower bound must be positive")
    require(decay > 0, "gradient-decay upper bound must be positive")

    radius_requirement = Fraction(128 * 22, 7) * decay ** 2 / m ** 2
    radius = max(1, ceil_fraction(radius_requirement))
    half_width = period / 2 if derivative == 0 else min(
        m / (2 * derivative), period / 2
    )
    mass_lower = m * half_width / 2
    return radius, half_width, mass_lower


def volume_root_upper(radius: int) -> int:
    """Integer q >= sqrt(|B_R|), using pi < 22/7."""
    require(
        isinstance(radius, int) and radius >= 1,
        "radius must be a positive integer",
    )
    return ceil_sqrt_fraction(Fraction(88 * radius ** 3, 21))


def divfree_curl_error_period_upper(
    tracking_constant: Fraction,
    period: Fraction,
    exponential_decay_upper: Fraction,
) -> Fraction:
    """Bound one-period integral of ||curl E||_2 from global dot-H1 tracking.

    If ||grad E(s)||_2 <= C_E exp(-kappa*s) for s >= s_n, then
    exp(-kappa*s_n) <= exponential_decay_upper and the Hodge identity gives
        integral_[s_n,s_n+S] ||curl E(s)||_2 ds
        <= C_E * S * exponential_decay_upper.
    The exact constant 1 uses div E = 0; the general Hodge inequality also
    gives ||curl E||_2 <= ||grad E||_2 without that assumption.
    """
    constant = Fraction(tracking_constant)
    length = Fraction(period)
    decay = Fraction(exponential_decay_upper)
    require(constant >= 0, "tracking constant must be nonnegative")
    require(length > 0, "period must be positive")
    require(decay >= 0, "exponential-decay upper bound must be nonnegative")
    return constant * length * decay


def bkm_per_period_lower(
    profile_vorticity_mass_lower: Fraction,
    radius: int,
    curl_error_period_integral_upper: Fraction,
) -> Fraction:
    """Lower bound A_R/(2*sqrt(|B_R|)) for one late DSS period.

    profile_vorticity_mass_lower is a lower bound for
        A_R = integral over one profile period of ||curl W(s)||_{L2(B_R)} ds.
    curl_error_period_integral_upper bounds the corresponding integral of
    ||curl E(s)||_2. It must be <= A_R/2.
    """
    mass = Fraction(profile_vorticity_mass_lower)
    error = Fraction(curl_error_period_integral_upper)
    require(mass > 0, "profile vorticity mass lower bound must be positive")
    require(error >= 0, "curl-error upper bound must be nonnegative")
    require(radius >= 1, "radius must be a positive integer")
    require(
        error <= mass / 2,
        "curl tracking error consumes more than half the profile mass",
    )
    denominator_upper = volume_root_upper(radius)
    return mass / (2 * denominator_upper)


def h83_supremum_power18_lower(
    bkm_integral_lower: Fraction,
    time_scale_upper: Fraction,
    dissipation_upper: Fraction,
    k83_upper: Fraction,
) -> Fraction:
    """Lower bound for sup_I ||u||_{dot H^{8/3}}^18.

    Uses B^20 <= K^20 * D * |I|^19 * M^18, where B is the BKM
    integral lower bound, D bounds integral_I ||grad u||_2^2, and K is
    a certified upper bound for the Fourier interpolation constant.

    time_scale_upper bounds the physical duration of the interval used.
    For J_{lambda,delta}=[T-lambda*delta,T-delta], use
    (lambda-1)*delta. For N consecutive DSS periods starting at s_n, their
    physical duration is tau_n*(1-exp(-N*S)) <= tau_n.
    """
    bkm = Fraction(bkm_integral_lower)
    duration_upper = Fraction(time_scale_upper)
    dissipation = Fraction(dissipation_upper)
    constant = Fraction(k83_upper)
    require(bkm > 0, "BKM integral lower bound must be positive")
    require(duration_upper > 0, "time-scale upper bound must be positive")
    require(dissipation > 0, "dissipation upper bound must be positive")
    require(constant > 0, "interpolation constant upper bound must be positive")
    return bkm ** 20 / (
        constant ** 20 * dissipation * duration_upper ** 19
    )


def main() -> None:
    # Illustrative rational inputs only; these are not values certified for W.
    radius, half_width, mass_lower = profile_mass_lower_from_peak(
        Fraction(23), Fraction(100), Fraction(1, 3), Fraction(10)
    )
    error_period_upper = divfree_curl_error_period_upper(
        Fraction(1), Fraction(1, 3), Fraction(1, 100)
    )
    bkm_period_lower = bkm_per_period_lower(
        mass_lower, radius, error_period_upper
    )
    window_ratio = Fraction(4)
    log_window_lower = log_lower_bound(window_ratio, terms=8)
    period_upper = Fraction(1, 2)
    period_count = complete_periods_lower_bound(
        log_window_lower, period_upper
    )
    require(period_count >= 1, "illustrative window contains no guaranteed complete period")
    bkm_interval_lower = period_count * bkm_period_lower
    delta = Fraction(1, 10_000)
    window_duration_upper = (window_ratio - 1) * delta
    m18_lower = h83_supremum_power18_lower(
        bkm_interval_lower, window_duration_upper, Fraction(1), Fraction(1)
    )
    print("illustrative radius:", radius)
    print("illustrative phase half-width:", half_width)
    print("illustrative profile mass lower:", mass_lower)
    print("illustrative BKM lower per period:", bkm_period_lower)
    print("illustrative log-window lower:", log_window_lower)
    print("illustrative complete-period lower bound:", period_count)
    print("illustrative H83 supremum^18 lower:", m18_lower)


if __name__ == "__main__":
    main()
