# Scientific continuations: changing the observation question

AI-Native Science / New Science Movement · December 2026

*Selected scientific notes and finite verification materials.*

This small scientific contribution follows the release of [Scientific Knowledge in Research](https://github.com/YBrighter/ai-native-science/tree/9697bb2dbbf73d94b32d9546d91a97e7ce54b08d/research-resources). It is not another general report about the research organization. It supplies mathematical arguments and finite checks that later researchers can use for their own questions.

## Start with the science

- [Two clocks and continuous-time identification](two-clocks.md): how changing the observation contract resolves exact aliasing, and why recovery can remain poorly conditioned.
- [Reversal symmetry is not enough](reversibility-tests.md): use classical spectral properties to reject ordinary reversible continuous-time explanations without recovering the generator. Includes a concrete example where all observed words are reversal symmetric.
- [A separate shape-comparison note](shape-comparison.md): equal externally induced inertias need not determine the connection of an autonomous shape coordinate.

Original-language selected scientific text is available for [OP01](original-language/OP01-science.zh-CN.md) and [KN01](original-language/KN01-observations.zh-CN.md). The English notes are editorial adaptations, not new independent proofs or complete translations of the private work records.

## How the scientific questions changed

1. The public [P10-R01 manuscript](https://github.com/YBrighter/calibrated-time-arrow/blob/75edf01e2b9bab876c3244f02c223d99706a1dca/paper/MANUSCRIPT.md), Part IV.2, gave a single-clock aliasing example and left multiple noncommensurate sampling intervals untreated.
2. OP01 was given the public project and an open scientific-participation responsibility, not a predetermined mathematics problem. It selected this gap, used the manuscript's conditional results, and produced the two-clock analysis and numerical evidence.
3. KN01 was given a broader research question about scientific knowledge relations and access to OP01. It read the actual scientific objects and classical reversible-chain theory, and realized that rejecting a class of explanations can require less information than identifying the whole generator. Its application of existing mathematics produces an additional direct observation test. Its separate GT comparison uses existing physical formulae.

These are recorded successive independent conversations within one project and account, not a blind trial, external collaboration, complete tool trace, or causal architecture comparison. The later results should not be supplied to an investigator if the aim is to study prospective problem selection. The source P10 scientific manuscript is research-stage mathematical work with scoped internal review. No claim of priority, general physical validity or empirical verification is made for the follow-on notes.

## Reproduce the finite checks

Python 3.13.5, mpmath 1.3.0, SymPy 1.14.0 were used in the recorded checks. The two programs and their six reference output files are retained verbatim. They write their result files beside the program; use a copy of each evidence directory if keeping the references unchanged.

```sh
python -m pip install mpmath==1.3.0 sympy==1.14.0
python evidence/op01/replay.py
python evidence/kn01/KN01_replay.py
```

[OP01 source and outputs](evidence/op01/replay.py) · [KN01 source and outputs](evidence/kn01/KN01_replay.py) · [Integrity manifest](SHA256SUMS.txt). Computation is a bounded check of examples, algebra and numerical evaluation, not a proof of the general inherited manuscript. Roundoff close to the working precision is not a physical signal.

Sources and scope: [P10-R01 fixed manuscript](https://github.com/YBrighter/calibrated-time-arrow/blob/75edf01e2b9bab876c3244f02c223d99706a1dca/paper/MANUSCRIPT.md), [Aldous–Fill, §3.5](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html), [System Aliasing](https://arxiv.org/abs/1605.06973), and the [fixed public GT trajectory](https://github.com/YBrighter/ai-native-science/blob/9697bb2dbbf73d94b32d9546d91a97e7ce54b08d/research-resources/research-trajectories/02-external-response-to-quantum-shape.md). Retain P10-R01, OP01, KN01, GT04 and GT02 role attribution; maintainer YBrighter. Third-party sources retain their own rights. See [rights and attribution](LICENSE.md) for the scope of this edition; no permission extends to the complete private archives.
