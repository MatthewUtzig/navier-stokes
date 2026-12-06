# NS-07 terminal stability: exact stable Green-tail criterion

**Date:** 2026-12-06  
**Status:** conditional ODE/energy lemma and proof-obligation refinement. It is not a Navier–Stokes shadowing theorem.

## 1. The terminal amplification problem

Let tau=T-t and K>=0. The scalar comparison equation
[
y'(t)=\frac K{T-t}y(t)+f(t)
]
has the exact integrating-factor identity
[
\frac d{dt}\big(\tau^K y(t)\big)=\tau^K f(t).
]
Thus
[
y(t)=\tau^{-K}\left[
\tau_0^K y(t_0)+\int_{t_0}^t(T-s)^Kf(s)\,ds
\right].
]
The bracket contains a homogeneous-mode coefficient. Unless it is cancelled, even a small forcing can leave a term proportional to tau^{-K}.

The unique initial value that cancels this terminal homogeneous mode is
[
\tau_0^K y(t_0)=-\int_{t_0}^T(T-s)^Kf(s)\,ds.
]
For that selected trajectory,
[
oxed{y(t)=-\tau^{-K}\int_t^T(T-s)^Kf(s)\,ds.}
]
If |f(t)|<=F tau^beta and K+beta+1>0, then
[
|y(t)|\le\frac F{K+\beta+1}\tau^{\beta+1}.
]
This is the exact stable Green-tail estimate. It depends on terminal cancellation, not merely on a small unweighted forcing norm.

## 2. Energy version with an explicit additional hypothesis

Let E(t)>=0 be a perturbation energy and suppose, for some C>=0 and beta in R,
[
\left|\frac d{dt}\left(\tau^{2K}E(t)\right)\right|
\le C\tau^{2K+2\beta}.
	ag{2.1}
]
Assume also the terminal selection condition
[
\lim_{t\uparrow T}\tau^{2K}E(t)=0.
	ag{2.2}
]
If 2K+2beta+1>0, integration of (2.1) from t to T gives
[
\boxed{E(t)\le
\frac C{2K+2\beta+1}\tau^{2\beta+1}.}
	ag{2.3}
]
Consequently, if beta>-1/2,
[
\|w(t)\|_2=E(t)^{1/2}
\le\left(\frac C{2K+2\beta+1}\right)^{1/2}
\tau^{\beta+1/2}\longrightarrow0.
]
The exponent threshold is sharp for this power-counting estimate: beta=-1/2 gives only an O(1) bound, and beta<-1/2 gives no decaying bound.

## 3. Why this does not follow from the usual forward energy inequality

The standard difference estimate has the one-sided form
[
E'(t)\le\frac{2K}{\tau}E(t)+G(t).
]
It implies
[
\frac d{dt}(\tau^{2K}E(t))\le\tau^{2K}G(t),
]
but does **not** imply the absolute derivative estimate (2.1). Integrating a one-sided upper bound forward from t0 retains the initial homogeneous-mode contribution. A terminal limit (2.2) cannot simply be inserted to reverse that inequality.

Therefore (2.1)-(2.2) are additional theorem obligations. A Navier–Stokes proof must obtain them from a genuine two-sided perturbation identity/estimate, a terminal stable-manifold construction, or another independently justified cancellation mechanism. It is invalid to infer them from small residual norms alone.

## 4. Implication for NS-07

For the difference energy in the NS-07 programme, take
[
G(t)=\nu^{-1}\|R(t)\|_{\dot H^{-1}}^2.
]
A residual bound \(\|R(t)\|_{\dot H^{-1}}\lesssim\tau^\beta\) supplies the power on the right side of the *one-sided* energy inequality. It does not establish (2.1), nor does it tune the homogeneous perturbation mode.

The next decisive target is therefore not simply a smaller residual. It is a verified terminal selection/cancellation condition together with a two-sided weighted perturbation estimate in a norm strong enough to control the desired H1 tracking. The H1 nonlinear estimate must be proved separately; an L2 estimate alone cannot transfer gradient blow-up.

## 5. Reproduction and scope

Run:
`python3 -B -W error research/check_ns07_terminal_stable_green_20261206.py`

The checker verifies exact rational exponents, integrating-factor cancellation, and the beta=-1/2 threshold. It does not prove that a Navier–Stokes perturbation satisfies (2.1) or (2.2), and it does not construct the required stable manifold.

**Conclusion:** terminal amplification can be neutralized in the scalar model by selecting the homogeneous coefficient using the future forcing tail. For a PDE, this is a precise additional stability mechanism to prove—not a consequence of an ordinary forward Gronwall estimate.
