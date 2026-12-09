# Additional source: matching a rank-three product group to visible gauge couplings

**Information boundary:** this was not in the original 15-member KU03/04 selection. KU03 retrieved the complete CP202 archive to answer the gauge-matching question and read this manuscript. The original `replay.py` is newly included in this resource edition from that same locked parent; its execution here is EO01 reproduction, not a claim that KU03 ran it. No full CP202 archive is included.

[Actual scientific manuscript](unification/SCIENCE.md) · [Actual saved numerical results](unification/results.json) · [Original matching solver](unification/replay.py)

The manuscript develops CP201 `chiral_parent`, **not** the two-condensate `uv_chiral` model. Read that [parent's field table, action and §§3–6](../initial/sources/201/chiral_parent/SCIENCE.md) first. The following is an English guide to the dependency, preserving the original scientific conditions.

## What you can inspect and use

In §1 the link has a rank-three v VEV, r=4m_Q/(λv), m_X=λv/r. Gauge inverse couplings A_i=α_i⁻¹ are projected onto the two parent couplings by

```
(A1,A2,A3) = A5(1,1,1) + A4(8/5,0,1)
D = A1 + 3 A2/5 − 8 A3/5 = 0
K = A1/3 − 4 A2/5 + 7 A3/15 = A4 > 0.
```

Read the actual mass table: the two physical color-octet poles have a joint product 2λ²v², and the auxiliary color chiral block has one gauge null direction. These relations prevent independent manipulation of threshold masses. At fixed μ_w and N, §2 uses the Higgs product `P_H = |ab−μ_H μ_C| μ_w/(v²|μ_H|)` in the projected matching equation. In the weak bounded-coupling, leading-log hierarchy the apparent gain from r≪1 disappears when the full SU(4) adjoint at m_X is decoupled above v; the corrected term is +(13/11)log r. For r≫1 one must evaluate SU(4) at its own breaking scale, giving −(20/11)log r. Both decrease the required positive inverse coupling. The minimal r=1 example at g5=.75, g4=2 gives a *formal* A4≈−6.785; it is not a matched physical solution. `minimal_model` in the JSON contains the fixed-coupling r scan, not fitted solutions at each r.

Section 3 adds a vectorlike 10 pair and a propagating 24, with the actual renormalizable superpotential

```
W_new = Mcal Tr Σ²/2 + ζ Tr(Σ Q barQ)
        + barU [m10 + η ρ_wedge²5(Σ)] U.
δ = ζ v²/Mcal,    Σ_c = −2δ/5,    Σ_w = 3δ/5.
m10 = μ_Q − ηδ/5.
M_Q' = |μ_Q|,    M_U' = |μ_Q − ηδ|,    M_E' = |μ_Q + ηδ|.
```

The incomplete thresholds are thus derived from the link rather than assigned arbitrary masses. Their effects include positive differential logarithms in D and K, while the full 10 pair has equal total one-loop index (3,3,3). The small Q' mass requires an additional cancellation. The 24 contributes its own mass blocks and visible threshold. The solver follows the actual pole list, confines/replaces preon degrees of freedom, and solves all three matching equations. Its default inputs are defined in `Inputs`; the source gives the precise fixed values and physical approximations.

| Existing matching case | v (GeV) | A4 | g4 |
|---|---:|---:|---:|
| One-loop | 5.11383e16 | 2.50723 | 2.23876 |
| Gauge-only two-loop light running, one-loop heavy matching | 5.13147e16 | 3.36478 | 1.93253 |

The second case has an actual color-bridge relative coefficient of 1.31158e−6 at fixed same Yukawas, μ_w=3 TeV and the indicated normalization. The result is not a lifetime. The output provides the named physical poles, differential beta charges, residuals, and sensitivity cases, including α_s and an added fixed top-Yukawa trace. The original script can be rerun as-is (see [reproduction instructions](../REPLAY.md)); this edition's re-run matched the archived JSON byte for byte. This checks the original calculation, not independent validation of the assumed truncation, strong K, all higher-loop effects, or the low-energy measurements.

The common-budget constraint is explicit: baseline visible b5=4; the 10 pair costs 3; the 24 costs 5. Above the full mediator threshold b5=−4. The original result demonstrates a positive finite-window match, not complete weak asymptotic freedom. The 10 here is a split spectator with vector charge, **not** automatically the propagating heavy-flavor 10 from `families`. The choice of a cutoff versus a full weak-UV requirement therefore changes how the same scientific resource can be used. Section 5 identifies what else must change in the stipulated renormalizable splitting class. No new proposed action is introduced here.
