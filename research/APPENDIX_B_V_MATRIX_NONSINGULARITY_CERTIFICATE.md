# Exact interval-matrix nonsingularity witness

**Status:** reusable exact-rational verifier primitive; no actual Appendix B certificate or V-matrix data are available.

For a square rational interval matrix [A], let A0 be its midpoint and R=A0^-1 when A0 is nonsingular. Enclose B=I-R[A] with exact interval arithmetic. For positive rational weights w_i define
||x||_(infinity,w)=max_i |x_i|/w_i and
q_w=max_i (1/w_i) sum_j w_j sup{|b|: b in B_ij}.
If q_w<1, every represented point matrix is invertible: the induced weighted infinity norm is submultiplicative, ||I-RA||_(infinity,w)<=q_w<1, and the Neumann series makes RA invertible. Since R is invertible, A is invertible.

The default weights are all one. An inconclusive result is not a singularity assertion. For the interval matrix
A=[[1,[-10,10]],[[-1/1000,1/1000],1]],
the midpoint is I and hence R=I. The unweighted bound is 10; weights w=(100,1) give q_w=max(10/100, (1/1000)*100)=1/10, certifying every matrix in this interval box as nonsingular.

The implementation accepts only exact integers, Fractions, or rational strings. It validates a strictly positive weight vector of the matrix dimension and uses q_w (not the unweighted row sum) for the certification decision and returned metadata.

Run the regression suite with Python unittest from the research directory. Tests cover interval enclosures, residual corners, singular midpoint, invalid weights and the weighted example.

Scope: this is a sufficient verifier primitive. The real Appendix B matrix V and its certificate are not available here; this does not verify the paper certificate or establish blowup.
