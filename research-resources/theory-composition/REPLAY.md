# Reproducing the existing finite calculations

Python 3 with NumPy, mpmath, SymPy and SciPy already installed is required. No network, automatic package installation, private archive or new model search is needed. Run without `-O` (assertions are part of the checkers). The original numerical source programs write adjacent result files; the wrapper copies them to temporary directories so the archived source and output bytes remain intact. Inspect the six scripts before execution.

From this directory:

```sh
python verify.py --sources-only
python verify.py --initial
python verify.py --dependency
python verify.py --observed
```

Or use `python verify.py --all` to run all six. The initial checks execute the unchanged CQ81, CQ84 and second-layer parent scripts. They do not access later answers. The dependency check executes the unchanged CP202 unification solver, including the one-loop and restricted two-loop matching roots. The observed checks execute the portable KU03 science checker and the unmodified KU04 checker. Each output is compared with the saved JSON; exact bytes are reported separately from structural JSON equivalence, and a mismatch is reported rather than silently accepted. Different numerical-library versions may alter rounding. Mode-specific source verification is restricted to the materials used by that mode; the initial mode never reads the dependency or observed files. A source-only check verifies the SHA-256 for each source/observed member against `SOURCE-MAP.json`, without executing code. It does not verify the complete historical archives (not included here). Use the actual source map and individual original manuscripts if you only need one specific identity or matrix.

`verify.py` is an EO01 wrapper, not an original scientific research program. The historical code itself includes numerical witnesses and finite assertions. Re-executing a model-specific program is reproducibility, not independent proof of all assumptions. KU03/04 do not rerun CP201's direct two-background-gluon integral; CP202 unification replays only the stated truncations, not a full nonperturbative UV theory, all soft/Kähler effects, or empirical fitting. Numerical output is not a physical error estimate. The resource contains no requirement to reproduce the earlier researchers' conclusions.
