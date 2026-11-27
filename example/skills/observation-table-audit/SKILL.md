---
name: observation-table-audit
description: Audit public observational tables for time, units, coverage, missingness, quality flags, and reproducible aggregation before using or comparing a derived result.
metadata:
  version: "0.1.0"
---

# Audit an observation table

Start from the provider's description and the exact accessible product. Keep the source version or retrieval date, bytes digest, rights, and any unverified parts of retrieval. A listing, a successful download, and a checked observation are separate facts.

- Identify the observation unit, station or population, time basis and window, units, calibration scale, filters, quality flags and missing-value encoding if relevant. Distinguish instrument uncertainty from variability and coverage.
- Write the admissible population before aggregating. Count eligible rows and empty groups before computing a statistic. Keep excluded groups visible. If comparing published and reconstructed products, compare their sampling and aggregation rules and establish which source observations they share. Matching results on shared measurements do not establish independent measurement support.
- Record the exact accepted selection, calculation or reproduction instructions, a diagnostic counterexample or limitation, and the smallest reusable conclusion. Track the provenance and use of any earlier contribution. Report blocked or insufficient when the needed inputs or semantics are unavailable.
