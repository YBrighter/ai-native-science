# Curvature, focusing and the operator domain (CP169 optical)

Later editorial English guide to the [original scientific manuscript](SCIENCE.zh.md). Selected equations and reasoning are retained; consult the Chinese text for the complete symbol estimates and proofs.

## §§1–2: physical trace and endpoint comparison

For `ds²=-f dt²+f⁻¹ dr²+r² dΩ²`, `f>0` on a compact annulus, take the optical coordinate `x=∫dr/f`, `p=f/r`, and `ψ=√(4π) rX`. A massless neutral spherical test scalar has the true radial potential `V=p'+p²=ff_r/r`. On the outgoing trace `y(u,x)=ψ(u+x,x)` the energy and symplectic form are (2)

\[
 H_K^{cl}=\tfrac12\int_0^L |y'-py|^2 dx,\quad
 \Omega(y_1,y_2)=\int_0^L(y_1y_2'-y_1'y_2)dx.
\]

The focusing is (4)

\[
 \mathcal F=G\int_0^L w|y'-py|^2dx
 =G\int_{z_a}^{z_b}|\partial_z y-y/(2z)|^2 dz,\quad w=1/(rf).
\]

The original derives the completeness of the actual characteristic modes using the compact injective skew-adjoint operator on the classical energy space. It is not merely a projection of standing waves to an assumed characteristic space. Comparing each true potential with a zero-potential circle gives the bound (6)

\[
 |\beta_{jn}|\lesssim\frac1{\sqrt{jn}(j+n)}+\frac1{(jn)^{3/2}},\qquad \sum_{j,n}(j+n)|\beta_{jn}|^2<\infty.
\]

The coordinate comparison in (7) has an endpoint term proportional to the difference of `1/(m+nd₁)` and `1/(m+nd₀)`, with `d₀=Laf(a)/(z_b-z_a)` and `d₁=Lbf(b)/(z_b-z_a)`. In dyadic bands the unmatched term is at least order `1/N`; it is not Hilbert–Schmidt over all bands. With matched slopes the remainder is bounded by `C sqrt(mn)/(m+n)^3`, including the finite energy-weighted sum. The original retains the true curvature potential through the implementable comparison, and extends to `f → NC` in the optical-speed expression for a general positive static lapse.

## §3: direct obstruction in the Killing representation

Let `g_n=q_n'-p q_n` for the true normalized Killing trace modes. The number and anomalous blocks are given in (8). In `m,n∈[N,2N)` the latter has the actual leading term (9):

\[
 \mathsf B_{mn}=\frac{iG}{L}\frac{\sqrt{\omega_m\omega_n}}{\omega_m+\omega_n}[w(L)-w(0)]+O(N^{-1}).
\]

When unmatched, the band Hilbert–Schmidt norm is at least `cN`, while the number-block norm is at most `CN`. The proof uses a normalized two-particle vector produced by the pair block and its superposition with the vacuum, with sufficiently small fixed coefficient, to make the Wick expectation at most `−c'N`. No finite constant shift can make that form semibounded. This is a statement on the full radial test-field Fock domain with the stated ordering, not a no-go for all renormalizations.

## §4: matched endpoints, different notions of control

In the matched Killing Fock representation, transport the positive Bessel operator `F_B=dΓ(2G k_j)`. The weighted estimate gives

\[
 C_B=\sum_{j,n}2Gk_j|\beta_{jn}|^2<\infty,\qquad \hat F_K=\hat F_B-C_B I. \qquad (10),(11)
\]

The equality is by closed forms on the common domain of `H_K^(1/2)`. Thus the shifted operator has compact resolvent and finite-rank bounded windows. But a nonconstant `w` gives off-diagonal number elements between distinct Killing energies through the Fourier coefficient in (12). The two operators do not strongly commute in that case; finite spectral windows of focusing need not be preserved by Killing time.

For the particular matched Schwarzschild–de Sitter cavity, the source computes the next high-band pair term:

\[
 \mathsf B_{mn}=\frac{G}{2L}\left[\frac{J}{\sqrt{\omega_m\omega_n}}+
 \frac{\Delta w'\sqrt{\omega_m\omega_n}}{(\omega_m+\omega_n)^2}\right]+O(N^{-2}), \quad (12a)
\]

where `w*=w(0)=w(L)`, `J=∫(w*−w)p² dx` and `Δw'=w'(L)−w'(0)`. For this strictly concave `rf`, both coefficients are positive. Each sufficiently high disjoint band gives a nonzero lower bound to the squared pair norm. The sum diverges: the Killing vacuum is in the focusing form domain but not its operator domain, hence it has finite focusing expectation and divergent second moment. This does not contradict (10) or the existence of the closed self-adjoint operator.

## §§5–6: parameters and reusable witness

`f=1−2M/r−Λr²/3`. Ordinary Schwarzschild has strictly increasing `rf`, so positive-width endpoints cannot match. For the SdS example take `M=1, a=7/2, b=5, Λ=4/73`; `rf` has equal endpoints `157/219` with positive interior. The true potential changes sign. Neighboring regions of masses `49/50` and `51/50` at the same cosmological constant give effective walls with positive surface densities and pressure/density ratios about `0.14053, −0.91369`. The source does not quantize these wall materials or their backreaction.

The supplied [original code](replay.py) compares the two actual spectra and pair blocks, evaluates the second-term prediction, and refines both the quadrature and Galerkin basis. Inspect `band_results` in [results.json](results.json). A finite band cannot establish an infinite second moment; use the uniform remainder and positivity in the manuscript. This example enables a reader to ask whether mean focusing, operator-domain control or dynamical preservation is required by their own intended observable.
