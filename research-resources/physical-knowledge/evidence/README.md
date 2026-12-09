# Selected executable evidence (unchanged historical programs)

The four Python files here are copies of public research programs, byte-identical to their pinned public versions. Reference data/logs are also historical public files. They are finite and limiting-model checks, not a proof checker for the continuum or arbitrary systems. Review the scripts before execution. All write outputs locally; run in a fresh temporary copy to preserve reference files.

Tested in Python 3.13 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, NetworkX 3.6.1, mpmath 1.3.0. A different numerical environment may vary floating-point outputs. Install these dependencies in an isolated virtual environment if necessary. From a copy of `evidence/`:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python time-arrow/check_z01.py > time-arrow/actual.log
python cis/replay.py
python leq/check_sharp_constant.py
python leq/independent.py
```

Compare `actual.log` to `time-arrow/Z01-expected.log`; compare `cis/results.json`, `leq/sharp_constant.json` and `leq/independent.json` to the respective `_reference.json` files. For a different platform use the original assertions and numerical comparisons, not only byte equality. `leq/replay004/checks.json` is input data, not this run's new result.

| Program | What is checked | What is not checked |
|---|---|---|
| [Z01](https://github.com/YBrighter/calibrated-time-arrow/blob/75edf01e2b9bab876c3244f02c223d99706a1dca/reproduce/check_z01.py) | Rational finite-word comparison/reversal and oblique algebra | Arbitrary dimension, complete embedding proof |
| [CIS replay](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/internal-structure-and-stability/evidence/cis/replay.py) | Finite lattice and exact analytic alternating bounds | Continuum 3D scattering or uniform inverse beyond specified contracts |
| [LEQ sharp constant](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/evidence/check_sharp_constant.py) | Optimal two-mode construction in the critical limiting relative unitary | Uniform joint limit or actual finite-ε evolution |
| [LEQ independent](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/series/matter-geometry/low-energy-equivalence/evidence/independent.py) | Fixed-potential roots, limiting rates, graph Taylor expansion and complex-flux counterexample | New theory or review of full proof |

Attribution: AI-Native Science contributors; original module/role credits Z01 (P10 independent exact finite checks; see P10-R01 manuscript Part V), CIS-R (final review), LEQ-R (independent review). YBrighter maintains the source repositories. Code is MIT ([license](LICENSE-MIT)); authorized evidence is CC BY 4.0 ([license](https://creativecommons.org/licenses/by/4.0/)). [P10 rights](https://github.com/YBrighter/calibrated-time-arrow/blob/75edf01e2b9bab876c3244f02c223d99706a1dca/LICENSE.md) and [P12 rights](https://github.com/YBrighter/p12-physical-structures/blob/01e9b239771ca5ec444ddf292a94c1c289975b8f/LICENSE.md) govern original attribution and exclusions. The only changes are selection, folder layout and this explanation, not source bytes. The linked source histories and full proofs remain authoritative.
