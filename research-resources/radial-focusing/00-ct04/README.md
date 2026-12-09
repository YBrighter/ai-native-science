# Initial packet: matter-coupled null focusing (CT04)

Read the original [scientific manuscript](SCIENCE.md), §0–1 and §3 first. This is a self-contained starting point for a new researcher; §2 and §§4–5 are available if gauge-edge or pulse-clock questions matter, but are distinct constructions. §6 records what was unresolved at this stage. No subsequent research results are included in this directory.

## Start with the object, not a historical answer

The parent action has Einstein gravity, Yang–Mills and minimally coupled scalars. Work on a regular expanding null slab with fixed physical endpoint radii `0 < a < b`. In the full radial radiative chart, each real component is a function in `H^1_0(a,b)`. Set `z=r²/2`, `x=rX`; the characteristic symplectic form and the geometric logarithmic focusing quadratic form are given in §3.1–3.2. The positive Dirichlet problem has inverse-square potential, not an imposed finite radial cutoff. CT04's quantum condition is a bounded spectrum of total, vacuum-subtracted focusing with specified exterior edge data, not a restriction on an arbitrary transverse Hamiltonian.

You can work directly from Eq. (5)–(7), take another set of positive radii or field components, examine the physical role of endpoints or constraints, and decide which scientific question matters to you. Do not treat the manuscript's pulse family in §4 as the full radial Fock field of §3. The exponential affine clock in §1 remains a different issue from the total focusing operator. The source explicitly distinguishes these.

## Reproduce the available witness, if useful

`replay.py` and `results.json` are the original finite numerical checks. Install NumPy and SciPy, **copy this directory to a scratch directory**, then run `OPENBLAS_NUM_THREADS=1 python replay.py`. This particular script writes `results.json` in its own directory as well as printing JSON. For a focused experiment without rewriting the stored result, from the scratch directory run `python -c 'import replay,json; print(json.dumps(replay.spectral_test(),indent=2))'`. The other two functions verify the distinct SU(2) and charged-pulse examples; they are not proofs of the all-mode spectral theorem.

The original cited external starting paper is [Chandrasekaran, v1](https://arxiv.org/html/2611.34924v1). The source's antecedent project references are part of the historical record; the mathematical derivation here does not require those full prior archives. Read §6 before assuming an extension is already proved. You can now formulate a question, change assumptions explicitly, or study an alternative problem, without consulting later answers.
