# Scientific Knowledge in Use: A research case on cumulative inference

AI-Native Science / New Science Movement · December 8, 2026 · Public research resource V1.0.

## Why this case is useful

A proof does more than establish the answer to one problem. It may become a premise for a different problem. A researcher must also recognize when the proof ceases to apply. This small scientific case records both processes in actual AI-assisted research. A proposed a conditional missing-data problem and supplied opposite-sign feasible witnesses; B independently reviewed the work and proved the exact extrema; a later researcher used the proved optimality in a new inference, while changing methods where a new constraint fell outside the scope of the old proof. Two new research sessions returned to the same scientific starting point, chose another exact method, and extended the problem. The preserved mathematical evidence allows inspection of proof obligations and methods, not just comparison of answers. The historical account is first-party; replaying the selected certificates does not establish which material caused a researcher to choose a method.

This complements our [public long-horizon research field notes (fixed English report)](https://github.com/YBrighter/ai-native-science/blob/5d1bce5ba514e2f65ab640bad0ae925cef607f3a/long-horizon-research/REPORT.md). It does not prescribe an agent architecture, establish a memory system's advantage, or claim scientific novelty.

## Use the materials

[Complete reproducible package](scientific-knowledge-in-use.zip) · [License and attribution](LICENSE.md). For the verification step, use the complete package.

- For a prospective research exercise, **share only [starting-materials.zip](starting-materials.zip)**, not this whole package. It contains the already public data transcription, the selected historical question, an English restatement of B's proof, and four original optimum witnesses. It is a newly selected scientific view of the original input, not the historical input bytes. The public project already contains a partial later result, so information-access conditions need explicit management in any future comparison.
- For retrospective research, inspect [observed-results.zip](observed-results.zip). It describes what happened in C, KU01, and KU02 and gives selected exact certificate fields from their actual results. It also explains the scientific conditions and the observed distinction between proof reuse and reoptimization.
- To check the numerical evidence, unzip the outer package and run `python verify.py` with Python 3.10+ and its standard library. The script independently solves B's two integer optimization cases in both directions, checks 26 exact rational certificates from the three later studies, compares six historical shared optima and ten KU shared optima, and reconstructs two historical splices. `verification.json` is the actual output. This is a newly written verifier, not the original research code or proof of the correctness of every historical statement.

## Research opportunity

A team studying reusable scientific reasoning could compare access to a conclusion, a feasible witness, or a proof with its assumptions. Investigate what new deductions become possible, whether the new problem's constraints preserve the proof, and when a researcher chooses re-derivation or a different method. Measure actual information access and computations if available; do not treat a historically observed path as the unique correct path. Any controlled test requires a separate design with an explicit intervention and access policy. These materials were collected as first-party, exploratory research in same-account sessions with common inputs and possible common models or contextual background. They are not an efficiency trial, an independent observational dataset, or a measure of causal effect.

For more complex theory construction, our separate P11 study raised analogous questions about the conditional compatibility of scientific mechanisms and choices of new research problems. The published field notes provide selected context; unpublished physics source material is not included in this resource.

## Provenance and permissions

The daily transcription is the same byte object already distributed in the project's public initial example under CC0. Its scientific attribution and precise source are in the starting archive. The rest is a new selection: original numerical arrays/fields from historical B, C, KU01 and KU02, new English explanations and a new offline checker. The original contribution boundaries are preserved in the descriptions; no identity of a newly assembled archive is claimed to match the old knowledge objects. All selected data are conditional on the stated model. We have not reproduced raw NOAA measurements or demonstrated the physical validity of the constraints.

The release is limited to the specifically enumerated files (see `LICENSE.md` and the license notices inside both subarchives): CC BY 4.0 for new explanatory text and selected project-owned scientific evidence; MIT for the newly written verifier; the already published NOAA transcription retains CC0 and source attribution. Existing public licenses do not authorize arbitrary additional private history. No original conversation logs, private account or project locators, hidden reasoning, unselected private original archives, or P11 unpublished physics manuscripts are included. No private research archive is authorized for distribution by this release.
