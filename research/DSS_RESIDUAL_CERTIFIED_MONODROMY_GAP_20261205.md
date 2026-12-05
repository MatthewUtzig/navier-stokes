# Residual-certified unitary monodromy phase gap on a damping interval
Date: 2026-12-05. Status: analytic finite-dimensional certificate reduction; no actual DSS monodromy or blow-up certified.
Parents: DSS_SHARP_POINTWISE_MONODROMY_INVERSE_20261205.md; DSS_PHASE_WEIGHTED_GREEN_RADII_GATE_20261205.md.

## 1. Endpoint error without a Gronwall exponential
Let K in L^1(0,S;C^{n x n}) be skew-Hermitian a.e., U'=-K U, U(0)=I and M=U(S). Let V be a piecewise absolutely continuous approximate fundamental matrix on a finite partition 0=t0<...<tN=S, with one-sided endpoint values. Define
  eta=||V(0+)-I||_op + sum_i int_(t_i)^(t_(i+1)) ||V'+K V||_op ds
      + sum_(i=1)^(N-1) ||V(t_i+)-V(t_i-)||_op.
Then ||V(S-)-M||_op<=eta. Proof: on each cell differentiate U(s)^*V(s), which has derivative U^*(V'+K V); its jump is U(t_i)^* times the V jump. Telescope and use unitarity. This works for a noncommuting K and piecewise polynomial V, without assuming exact joins or exact initial conditions. The defect and jump budgets must be certified for the actual K and V; finite sampling alone is not enough.

## 2. Exact phase-aware scalar reduction
Let Mhat=V(S-). If a certified real h obeys Herm(Mhat) <= h I in Loewner order, then Herm(M) <= (h+eta)I. By unitarity Herm(M)<=I and Herm(M)>=-I. Put c=min(1,h+eta). If c<-1 the assumed bounds are inconsistent. For r>0,
  (I-r M)^*(I-r M)=(1+r^2)I-2r Herm(M).
Consequently
  sigma_min(I-r M)^2 >= 1+r^2-2r c.
If r=e^(-int a) lies in a certified positive interval [l,u], the exact minimum of this lower bound is attained at
  rstar=min(u,max(l,c)),
  L=1+rstar^2-2*rstar*c.
Thus every d>0 with d^2<=L is a certified lower bound on the gap needed by the phase-weighted Green theorem. The minimizer is a rational clamp if l,u,c are rational. Do not choose the smaller endpoint value unless the vertex is outside the interval. The formula is sharp given only Herm(M)<=cI and r in the interval: for c in [-1,1] use a scalar unit complex phase with real part c (or its real two-dimensional rotation) and r=rstar.

A sufficient rational Herm(Mhat) upper bound is h=max_i(H_ii+sum_(j!=i) u_ij), where H=Herm(Mhat) and rational u_ij>=|H_ij|. Gershgorin, or the inequality 2|x_i x_j|<=|x_i|^2+|x_j|^2, proves it. A sharper h may be certified by exact/interval positive semidefiniteness of hI-H. The Hermitian bound can be computed on a realification for rational complex entries.

## 3. Independent direct residual lower bound
At a chosen positive center r0 suppose d0<=sigma_min(I-r0*Mhat). Set eps=max(|l-r0|,|u-r0|). Since
  r M-r0 Mhat=(r-r0)M+r0(M-Mhat),
  sigma_min(I-r M)>=d0-eps-r0*eta.
Take the maximum of this lower bound, zero and sqrt(L), or compare their nonnegative squares by rational arithmetic. The endpoint phase-aware route avoids the direct subtraction of the full error near r=1 when a good angular upper bound is available. Neither route assumes Mhat is unitary.

## 4. Rational separating example and caveats
Take Mhat a real 90-degree rotation, eta<=1/10, and r in [9/10,11/10]. Then h=0, c=1/10 and rstar=9/10, giving L=163/100. In particular d=5/4 passes d^2<=L. The damping-only bound min |1-r| is zero on this interval. This example certifies the scalar algebra conditional on the endpoint residual budget; it is not an actual profile computation.
The companion script checks rational clamp, phase Gram identity, Hermitian row-sum examples and the direct perturbation comparison on planar rotations. The analytic telescoping argument controls continuous evolution; the script does not validate K, V, a, their interval data or a PDE.
The next step is to obtain rigorous approximate skew fundamental-matrix trajectories and interval damping bounds from an actual candidate profile; the phase-aware nonlinear verifier also still requires residual and pressure/tail control.
