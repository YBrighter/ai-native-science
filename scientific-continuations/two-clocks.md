# Two sampling clocks and continuous-time identification

Editorial scientific note from OP01 (2026-12-09). [Collection](README.md) · [Selected original Chinese text](original-language/OP01-science.zh-CN.md)

## Observation contract and inherited results

Consider a finite, time-homogeneous continuous-time Markov generator G, a common known n-state space and positive stationary distribution π, a fixed known strictly positive row-stochastic emission matrix E with pairwise distinct rows and rank 2 ≤ r < n, and conditionally independent emissions. Each clock samples the same stationary dynamics. Let K_t = exp(tG), D_a = diag(E[:,a]), and h = n − r + 1. Observed word probabilities are

$$p_t(a_1\ldots a_l)=\pi D_{a_1}K_tD_{a_2}\cdots K_tD_{a_l}\mathbf 1.$$

The adjoint and operator norm are in L²(π); ordinary detailed balance means G=G*. We inherit the following conditional results from [P10-R01, Parts I, III and IV](https://github.com/YBrighter/calibrated-time-arrow/blob/75edf01e2b9bab876c3244f02c223d99706a1dca/paper/MANUSCRIPT.md). A nonsingular non-self-adjoint sampled transition differs from each same-contract self-adjoint positive-semidefinite comparator on a word of length at most 2h−1. A reversal witness can require length 2h. With a common weighted singular-value floor s>0, the maximum discrepancy η over words of length at most 2h+1 controls transition distance by C_s η. These are different statements; the shorter exact horizon is not a Lipschitz bound. The manuscript's general proofs were not all independently re-proved by OP01 or KN01.

For maximal exit rate R>0, uniformization G=R(S−I) with S stationary stochastic gives ||G||≤2R and σ_min(K_t)≥exp(−2Rt). The sufficient principal-log condition tR<π_const follows from the imaginary spectral bound by Gershgorin and analytic functional calculus. Single-clock aliasing can persist even with bounded rates when that sufficient condition is absent.

## A. Noncommensurate clocks

Let t,u>0 and t/u irrational. If both K_t and K_u are self-adjoint, their commuting integer powers, including inverses, have self-adjoint products. Hence exp(vG) is self-adjoint for every v in the dense additive group tℤ+uℤ. Continuity extends this to all real v; differentiation at zero gives G=G*. Thus a non-detailed-balance generator has a non-self-adjoint sampled transition at least at one clock, and the inherited exact comparison theorem applies there to each ordinary reversible CTMC comparator.

If two generators G,H have identical words of lengths up to 2h+1 at both clocks, take a finite common exit-rate bound for that pair. The inherited long-window inverse yields equality of their sampled matrices at both clocks. Their exponentials agree on the same dense group, hence everywhere; differentiation yields G=H. No prior numerical bound on exit rates is needed for exact pairwise uniqueness. A uniform stability assertion is different.

## B. Commensurate clocks with a sufficient rate restriction

Let t=pd, u=qd, for positive coprime integers p,q and d>0. Bézout gives integers m,k with mp+kq=1. Then exp(dG)=K_t^m K_u^k. If both long-window observations agree for G,H, they give the same exp(dG). If the common maximal rate bound satisfies dR<π_const, the principal logarithm recovers dG and dH, proving equality. If both original sampled transitions are self-adjoint, the recovered matrix is self-adjoint and, by the principal-strip condition, positive definite; its principal logarithm gives G=G*. This works even if tR and uR exceed π_const.

Without a rate restriction, a three-state circulating generator with clockwise and counterclockwise rates a,b>0 and a−b=4π_const/(√3 d) has centered eigenvalues −3(a+b)/2 ± i√3(a−b)/2. At d its phase is an integer turn. At every integer multiple of d the transition equals that of a reversible generator whose two rates both equal (a+b)/2. The two clocks give exactly the same all-word laws. This extends the original single-clock witness; dR≥π_const is not asserted to imply aliasing for every model.

## C. A deterministic stability estimate

Take positive integers m,k and δ=mt−ku>0 with δR<π_const (for irrational ratios arbitrarily small positive such combinations exist; for commensurate clocks Bézout and its integer shifts work). Define A_G=K_t(G)^m, B_G=K_u(G)^k, C_G=exp(δG)=A_G B_G^−1, and analogously for H. Then

$$(C_G-C_H)B_G=A_G-A_H-C_H(B_G-B_H).$$

This identity does not assume G and H commute. Stationary stochastic positive-time operators are contractions; telescoping powers and the inverse bound give

$$\|C_G-C_H\|\le e^{2Rku}\{m\|K_t(G)-K_t(H)\|+k\|K_u(G)-K_u(H)\|\}.$$

Writing η_t,η_u for maximum long-window word discrepancies and s=exp(−2R max(t,u)), the inherited inverse and the principal-log Lipschitz bound C_log(δ) yield

$$\|G-H\|\le C_{\log}(\delta)e^{2Rku} C_s(m\eta_t+k\eta_u).$$

In the smaller explicit regime ρ=exp(2Rδ)−1<1, log(I+X) and telescoping powers give C_log(δ)≤1/[δ(1−ρ)]. Otherwise use the inherited compact-class resolvent estimate if δR<π_const. The constants may be very large. This is a comparison between physically admissible generators, not a prescription to take logarithms of arbitrary noisy estimates. Choosing H=G* connects long-window reversal differences to the generator skew; actual sample-size claims still require statistical assumptions and known clock accuracy.

## D. A finite illustration, not an experiment

Set R=a+b=8, a−b=4π_const/√3, uniform π, and E rows (0.2,0.8),(0.5,0.5),(0.8,0.2). The pair of slow clocks 1 and 1.02 can recover the short-time transition at δ=0.02 algebraically. The explicit log-series multiplier before C_s is approximately 7.13×10^8. The original script evaluates the circle model and a noncommuting generator pair with 80-decimal arithmetic; it checks the exact identities and illustrates the potentially extreme noise amplification. See [source](evidence/op01/replay.py), [clock scan](evidence/op01/clock_scan.csv) and [results](evidence/op01/results.json).

The practical scientific distinction is between detecting an inconsistency with a reversible explanation, identifying an entire generator, and estimating its antisymmetric component with useful accuracy. More observations at the original aliased interval cannot break exact aliasing. A second clock may resolve exact ambiguity without resolving statistical conditioning. A directly accessible short observation interval can be much more useful than algebraically reconstructing one from long intervals.

Related established literature: Yue, Thunberg & Gonçalves, *Inverse Problems for Matrix Exponential in System Identification: System Aliasing* (2016), [arXiv:1605.06973](https://arxiv.org/abs/1605.06973), and [Systems Aliasing in Dynamic Network Reconstruction](https://arxiv.org/abs/1605.08590). The present note connects existing matrix-exponential tools with the inherited calibrated-word results; it makes no priority claim.
