# Run the historical numerical witnesses

All scripts and their adjacent `results.json` are unchanged original archive members. The source manuscripts contain the proofs; these numerical calculations are finite checks only. The seven historical output files were reproduced byte-for-byte in the EO02 packaging environment (Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0; one BLAS/OMP thread). Different environments may lead to harmless floating-point differences. No code connects to external services or requires a private archive.

Install dependencies in a local virtual environment if needed (`python -m pip install -r requirements.txt`); then, from this directory:

```sh
python replay_all.py --only ct04 focusing
python replay_all.py
python replay_all.py --only alignment --output-dir ./new-replay
```

The runner is a later editorial utility. It copies each original program and stored result to a fresh temporary directory, runs the original script there with single-threaded BLAS/OMP, checks the historical output against actual standard output and prints a structured JSON summary. CT04 writes a result file in its working directory, so running the runner rather than editing the source folder protects the original. With `--output-dir` it also saves actual output, stderr and the run summary in a *new* directory (must not already exist). It does not replace source results. A nonzero script return or unparseable output is a failure. Exact equality is distinguished from numeric agreement (relative `1e-8`, absolute `1e-10`); this tolerance is a packaging comparison only, not a new scientific acceptance criterion. Any comparison failure is reported with the first differences. Original assertions remain unchanged.

| Name | Historical program | Concrete calculation |
|---|---|---|
| `ct04` | [replay.py](00-ct04/replay.py) | Bessel roots, Galerkin comparison, finite occupation counts; separate SU(2) and pulse tests |
| `focusing` | [reproduce.py](10-cut/focusing/reproduce.py) | Cut profile FFT, Bessel-vs-flat mode norms, determinant tail and Laplace trace |
| `sewing` | [replay.py](10-cut/sewing/replay.py) | Common Fock matrix blocks, Trotter example, finite-window ordered transfer |
| `geometry` | [replay.py](20-physical-time/geometry/replay.py) | Actual optical shooting, symplectic comparison, RN walls and exact scalar background |
| `optical` | [replay.py](20-physical-time/optical/replay.py) | Curved radial spectra, positive/negative pair-form witnesses and refinement |
| `alignment` | [replay.py](30-backreaction/alignment/replay.py) | Local source detuning, full ray focusing, 3-mode metric response, physical clocks, commutator |
| `angular` | [replay.py](30-backreaction/angular/replay.py) | Actual angular spectral bands, fixed radial row limit and basis refinement |

The proofs, not the finite sample sizes, establish any claimed continuum or high-frequency limiting result. For example the finite positive angular bands cannot themselves prove a failure of global Hilbert–Schmidt convergence; that uses the uniform analytic limit in angular §3. No numerical test here establishes full quantum gravity or real-world feasibility of ideal reflecting boundary material.
