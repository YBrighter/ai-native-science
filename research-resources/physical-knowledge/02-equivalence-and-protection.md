# Does low-energy equivalence survive longer observation, or is it exact?

**Primary source (P12 LEQ):** [Low-energy equivalence of fixed microscopic interactions: collision boundaries, sharp time scales, and structural protection](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.pdf) ([fixed TeX](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex)). The two models below are independent physical contracts, not two cases of a proved universal theorem.

## 1. Arbitrary finite matching between different fixed microscopic potentials

Read [§3, local realizability, lines 73–103](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L73-L103) first. In a fixed even, nonnegative, bounded finite-range scalar potential class on an expanding hard-wall relative-coordinate box ±L/ε, the independent gradients near a positive two-layer potential permit different fixed potentials matching both parity scattering jets to arbitrary prescribed finite order. The effective coefficients are not assumed to be freely adjustable independently of microscopic realizability.

The [actual spectral splitting and uniform-budget theorem, lines 104–133](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L104-L133) use the exact inner/outer quantization equation, not long-time integration of a truncated effective generator. For the first unmatched jet coefficient dₚ,ₘ in parity p, fixed level n, and λₙ=(nπ/L)²:

```
E^B_{p,n} − E^A_{p,n} = ε^(2m+3) g_{p,n} + O(ε^(2m+4))
g_{p,n} = −(2/L) d_{p,m} λ_n^(m+1).
```

On common physical mean energy budgets `E ≤ C ε²`, subcritical free evolution over `Tε=o(ε^(−2m−3))` is uniformly equivalent. At the critical time a common two-mode preparation, a calibrated time, and a coarse event `|y|<L/2` give probabilities tending to `1/2 ± 4/(3π)`; absolute difference `8/(3π)`. Proof route: actual eigenvalue quantization → fixed-mode eigenvector convergence → mean-energy tail bound → critical relative unitary → actual coarse position measurement. The common clock and coherence are physical resources, not consequences of the system energy bound. This is not a claim of a physically available inverse-time echo.

The [optimal energy-constrained discrimination theorem, lines 134–158](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L134-L158) distinguishes the optimum over common pure preparations and general bounded terminal measurements from the one coarse event. With α=1/(m+1), A=maxₚ|2dₚ,ₘ/L|, Mα=maxᵤ>0 (1−cos u)/u^α:

```
D_C(s)^2 ~ 2(C−λ₁) A^α Mα |s|^α.
```

The order is ε→0 first and then s→0. Small high-mode weights allowed by the mean-energy constraint are essential. A fixed spectral cutoff can instead give linear-in-s distance. The error in the fixed-mode splitting is not uniform in growing indices; no joint-limit claim follows.

The [inverse uniqueness statement, lines 159–161](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L159-L161) uses established Weyl/Borg–Marchenko uniqueness in the fixed scalar potential and boundary class. Equality of every Taylor coefficient implies equality of that potential a.e.; otherwise some polynomial window has an order-one position difference. No general uniqueness of arbitrary microscopic theories or stable inverse from finite data follows.

**Actual evidence:** [independent check](evidence/leq/independent.py) reads the [historical fixed-potential data](evidence/leq/replay004/checks.json), calculates finite-potential roots, limiting rate and graph checks independently of the original program. [Sharp constant replay](evidence/leq/check_sharp_constant.py) evaluates the optimal two-mode construction in the limiting unitary; it is not a finite-ε long-time simulation. Reference files are retained unchanged. See [replay instructions](evidence/README.md).

## 2. An exact structure can protect the whole operation class

In the [hard-core graph model, lines 162–171](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L162-L171), compare exact hard-core bosons with spinless fermions at fixed k on a finite connected simple graph. The shared controls are diagonal occupation interactions and labelled local complex hopping on existing edges; observations include occupations and corresponding currents. The configuration-graph sign on each allowed hop is fixed by fermionic order. All closed configuration paths having positive sign is necessary and sufficient for an occupation-preserving common unitary intertwining all allowed Hamiltonians. Construct it by multiplying hop signs on paths from a reference configuration. If balanced, arbitrary time dependence and concatenation of these controls are protected, unlike the finite jet result. This is a known signed-exterior-power balance criterion, not claimed as a novel graph theorem.

**Concrete test:** a spatial tree is not enough. With two particles on a Y graph, the configuration graph has a negative six-hop exchange cycle. [Static onset and local discrimination, lines 172–182](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L172-L182) prove the sharp real-static position onset `K=2 ceil(L₋/2)` from root negative-walk length L₋, given positive real hoppings and the specified common scalar potential for attainment. The same even-order statement for nonreturn events fails with complex Peierls hopping; the triangle example has a cubic difference. The five local pulses on the Y give deterministic distinction by a common occupation readout. This does not require arbitrary configuration-dependent controls, but does require independent switchable edges and the stated control resources. The independent replay above includes integer all-transition Taylor and complex-flux checks.

## 3. Vanishing occupation is not an exact prohibition of virtual paths

The [finite-repulsion counterexample, lines 183–201](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/manuscript/main.tex#L183-L201) uses two particles on a three-site path, ordinary bosons with fixed U>0 and hopping J→0, compared to spinless fermions with the same one-body hopping. The strict hard-core path would be balanced. Yet the true bosonic low eigenvalues have second-order corrections; double-occupancy probability stays O((J/U)²) for all times, while at a calibrated time near πU/J² the boson transfers and the fermion returns. This uses actual spectral perturbation and controls phase errors, not just an effective Hamiltonian extrapolation.

The stronger fixed scalar-field example sets U=3D>0 and starts with common L=110. At `t=πD/(2J²)` the fermionic transfer probability tends to one and bosonic to zero, with mean energy above each ground state O(J²) and probability outside the common L,R subspace O(J²). Small actual leakage and small mean energy do not rule out virtual effects. These are separate finite models, not a modification of the expanding-box potential theorem.

## Bring your own candidate low-energy law

- If matching scattering coefficients or low-order effective couplings, ask which microscopic potentials can realize that match and what the first mismatch does to **actual** spectra. If your model meets the first contract, the source gives the precise critical exponent, actual readout and energy-budget argument. Otherwise use its proof structure as a diagnostic, not its exponent as a result in your model.
- If claiming permanent equivalence, seek an actual intertwiner of the entire shared preparation/control/readout algebra. In a graph statistics model, compute closed signs on the **configuration** graph, not just physical edges; the constructive sign map or a negative exchange cycle resolves the question in that contract. Distinguish a joint-map obstruction from the proof of an experimentally allowed distinguishing operation.
- If the protection depends on an excluded high sector, distinguish an exact kinematic constraint from large finite penalties. Analyze the Schur complement or actual spectral splitting at the physical observation time. The three-site model is a ready counterexample to the inference from vanishing occupancy to all-time equivalence whenever that inference is made without stronger assumptions.

The relation to the observation route is a decision about what counts as equality of physical behavior: which observables, preparations and controls, which comparison class, and what time/energy resources. It is not a unification of stochastic observation, shared excitation spectra and quantum statistics.
