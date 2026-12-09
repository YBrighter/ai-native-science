# Reversal symmetry is not enough to identify a reversible continuous-time explanation

Editorial scientific note from KN01 (2026-12-09). [Collection](README.md) · [Original-language scientific note](original-language/KN01-observations.zh-CN.md)

## A simpler question than recovering the generator

Use the stationary, time-homogeneous, conditionally independent emission contract in [Two clocks](two-clocks.md). For a chosen observed symbol let e_i=P(Y=a|X=i), m=πe, f=e−m1, and V=〈f,f〉_π. V is the variance of the calibrated conditional mean, not the variance of a single noisy Bernoulli reading. For t>0 and integer k≥1,

$$C_k=P(Y_0=a,Y_{kt}=a)-m^2=\langle f,K_t^k f\rangle_\pi.$$

A reversible CTMC generator H is self-adjoint, so exp(tH) is positive definite. By the spectral representation (see [Aldous–Fill, §3.5, equations 3.50–3.51](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html)), C_1=||exp(tH/2)f||²≥0. Also, for every self-adjoint sampled transition K, C_2=||Kf||². Cauchy–Schwarz therefore gives V C_2−C_1²≥0. This latter inequality requires self-adjointness, not positive semidefiniteness.

A negative C_1 excludes ordinary reversible continuous-time explanations without requiring calibration knowledge of V. A negative V C_2−C_1² excludes all self-adjoint sampled comparators with the given V and mean. Failure to violate these necessary conditions does not certify reversibility. C_1 uses two observations, and C_2 is available by summing the middle symbol in a three-word distribution. The result is a direct use of established mathematics, not a new general finite-word horizon or claim of priority.

## Apply it to the existing circle model

Use the three-state rates and binary sensor in [Two clocks](two-clocks.md). Here m=0.5, V=0.06. The circular spectrum gives

$$C_k(t)=0.06e^{-12kt}\cos(2\pi kt),$$

$$VC_2-C_1^2=-0.06^2e^{-24t}\sin^2(2\pi t).$$

- At integer t, there is exact aliasing with the original reversible generator; neither test separates them.
- At noninteger half-integers, K_t is self-adjoint but not positive semidefinite. All observed words are reversal symmetric, yet C_1<0 excludes ordinary reversible CTMC explanations. The P10-R01 exact non-self-adjoint comparison theorem is not applicable in this case.
- At other noninteger t, the determinant is strictly negative. The three-time criterion excludes the whole same-contract self-adjoint sampled class in this example. This is not asserted for arbitrary irreversible generators.

| t | C_1 | C_2−C_1²/V |
| ---: | ---: | ---: |
| 0.02 | 0.0468255 | −5.83207e−4 |
| 0.5 | −1.48725e−4 | 0 |
| 1 | 3.68653e−7 | 0 |
| 1.02 | 2.87706e−7 | −2.20168e−14 |
| 1.25 | 0 | −5.61457e−15 |
| 1.5 | −9.13799e−10 | 0 |
| 2 | 2.26508e−12 | 0 |

Exact zeros in this table follow from the analytic formula, not floating-point equality. At t=1.5 the two-time probability for the same symbol differs from that of any ordinary reversible CTMC comparator with the same mean by at least 9.13799e−10. The signal is tiny; choosing t=0.5 instead improves the gap by exp(12), if that observation interval is available. At t=1.02 the three-time determinant criterion is exact but extremely poorly separated. A mathematically distinguishable class need not be practically distinguishable under finite sampling.

For known m,V>0 and deterministic absolute error bounds ε_k on estimates ĉ_k, safe sufficient rejection tests are ĉ_1+ε_1<0 or

$$V(\hat c_2+\varepsilon_2)-\max(|\hat c_1|-\varepsilon_1,0)^2<0.$$

Propagate uncertainty in m and V separately when they are not known. This is not a statistical concentration bound or a sample-size theorem. Generalized time reversal with odd variables, changing sensors, correlated emissions, or nonstationarity requires a different argument.

## Actual evidence

The unchanged [KN01 program](evidence/kn01/KN01_replay.py) computes the matrix exponentials, word marginals, analytic covariances, two ordinary reversible controls, integer aliasing and half-integer reversal symmetry, and also the separate shape comparison. See [CSV](evidence/kn01/KN01_clock_checks.csv) and [JSON](evidence/kn01/KN01_checks.json). Finite checks supplement rather than replace the analytic reasoning.

This application of classical spectral theory to a retained example changes the scientific question: for some research purposes exclusion of an explanatory class is sufficient, and the full inverse problem is unnecessary. For others it remains essential. Retain both results and their distinct scopes.
