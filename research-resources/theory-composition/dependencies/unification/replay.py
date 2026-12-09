"""One-loop rank-three thresholds and gauge-only two-loop stability checks."""
from dataclasses import dataclass, replace
import json
from math import exp, log, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root, minimize_scalar


D = np.array([1., 3/5, -8/5])
K = np.array([1/3, -4/5, 7/15])
MSSM = np.array([33/5, 1., -3.])
SM = np.array([41/10, -19/6, -7.])
MSSM_2 = np.array([[199/25, 27/5, 88/5], [9/5, 25, 24], [11/5, 9, 14]])
SM_2 = np.array([[199/50, 27/10, 44/5], [9/10, 35/6, 12], [11/10, 9/2, -26]])
ADJOINT = np.array([0., 2., 3.])
TOP = np.array([26/5, 6., 4.])
MZ = 91.1876


@dataclass(frozen=True)
class Rep:
    color: int
    weak: int
    hypercharge: float
    copies: int

    def beta(self):
        color_index, color_casimir = {1: (0, 0), 3: (1/2, 4/3), 8: (3, 3)}[self.color]
        weak_index, weak_casimir = {1: (0, 0), 2: (1/2, 3/4), 3: (2, 2)}[self.weak]
        u1 = 3/5 * self.hypercharge**2
        b = self.copies * np.array([self.color*self.weak*u1, self.color*weak_index,
                                     self.weak*color_index])
        casimirs = np.array([u1, weak_casimir, color_casimir])
        return b, 4*np.outer(b, casimirs) + 2*np.diag(ADJOINT*b)


TRIPLET = Rep(3, 1, 1/3, 2)
DOUBLE = Rep(1, 2, 1/2, 2)
SINGLET = Rep(1, 1, 1., 2)
OCTET = Rep(8, 1, 0., 1)
SU2_ADJOINT = Rep(1, 3, 0., 1)
X4 = Rep(3, 1, 4/3, 2)
X5 = Rep(3, 2, 5/6, 2)
QUARK_DOUBLE = Rep(3, 2, 1/6, 2)
UP_SINGLE = Rep(3, 1, 2/3, 2)
SPECTRUM_NAMES = {
    "Higgs triplet pair": TRIPLET, "Higgs weak pair": DOUBLE, "charged singlets": SINGLET,
    "color octet": OCTET, "weak triplet": SU2_ADJOINT,
    "X4 pair": X4, "X5 pair": X5, "spectator Q pair": QUARK_DOUBLE,
    "spectator U pair": UP_SINGLE,
}


@dataclass(frozen=True)
class Inputs:
    alpha_em_inverse: float = 127.930
    sin2_theta: float = 0.23129
    alpha_s: float = 0.1175
    soft_scale: float = 3000.
    lambda_link: float = 2.
    r: float = 1.
    lambda_up: float = 1.5
    lambda_down: float = 1.5
    zeta: float = 0.5
    eta: float = 2.
    adjoint_mass: float = 4e17
    quark_double_mass: float = 1e4
    comp_multiplier: float = 10.
    lift_yukawa: float = .05
    kappa_c: float = 10.
    kappa_e: float = 1e8
    new_fields: bool = True


@dataclass(frozen=True)
class Threshold:
    name: str
    mass: float
    rep: Rep
    multiplicity: int = 1
    vector: bool = False

    def beta(self):
        b, B = self.rep.beta()
        if self.vector:
            return -2 * b, np.zeros((3, 3))
        return self.multiplicity*b, self.multiplicity*B


def run_interval(inverses, start, end, b, B, yukawa=None):
    if B is None:
        return inverses - b * log(end/start)/(2*pi)
    if yukawa is None:
        yukawa = np.zeros(len(inverses))

    def rhs(_time, a):
        return -b/(2*pi) - B @ (1/a)/(8*pi**2) + yukawa/(32*pi**3)

    solution = solve_ivp(rhs, (0, log(end/start)), inverses, rtol=1e-8, atol=3e-10)
    if not solution.success or min(solution.y[:, -1]) < 0:
        raise ValueError("Gauge trajectory left the perturbative matching chart")
    return solution.y[:, -1]


def measured_boundary(inputs, two_loop):
    a = inputs.alpha_em_inverse
    s2 = inputs.sin2_theta
    a_mz = np.array([(3/5)*a*(1-s2), a*s2, 1/inputs.alpha_s])
    a_soft = run_interval(a_mz, MZ, inputs.soft_scale, SM, SM_2 if two_loop else None)
    return a_soft - ADJOINT/(12*pi)


def strong_matching(v, inputs):
    v_c201 = v/2
    roots = np.array([-1., 0., 1.])
    d = np.array([1.25, -1.5])
    e = np.array([-1.25, .25, 1.25])
    messenger = roots[:, None] + np.r_[d, e][None, :]
    discriminant = np.array([np.prod((root_i-roots[roots != root_i])**2) for root_i in roots])
    parent_ratio = 1e-4 * inputs.comp_multiplier**1.5
    confinement = v_c201 * np.cbrt(abs(parent_ratio**2 * np.prod(messenger, axis=1)/discriminant))
    G = np.column_stack((np.ones(3), -1/(roots[:, None]+d)))
    R = np.diag(confinement) @ G * inputs.lift_yukawa
    return R/v, confinement, parent_ratio*v_c201, float(np.min(abs(messenger))*v_c201)


def sequential_poles(mass, high_dimension):
    high_rows = mass[-high_dimension:, :]
    _, high, right = np.linalg.svd(high_rows, full_matrices=True)
    low_columns = right[high_dimension:, :].T
    low = np.linalg.svd(mass[:-high_dimension, :] @ low_columns, compute_uv=False)
    return np.r_[high, low]


def higgs_spectrum(v, inputs):
    R, confinement, parent, min_mediator = strong_matching(v, inputs)
    h = np.array([.5, 0., 0.])
    null = -np.linalg.solve(R.T, h)
    N = sqrt(1 + null @ null)
    target_mu = inputs.soft_scale / v
    normal = R.T @ R - target_mu**2 * np.eye(3)
    mu_h = inputs.soft_scale * sqrt(h @ np.linalg.solve(normal, h))
    mu_c = inputs.kappa_c * mu_h
    m_e = inputs.kappa_e * mu_h

    weak = np.zeros((4, 4))
    weak[:3, :3] = R
    weak[3, :3] = h
    weak[3, 3] = mu_h/v
    weak_poles = v * sequential_poles(weak, 1)

    color = np.zeros((5, 5))
    color[:4, :4] = weak
    color[3, 4], color[4, 3] = inputs.lambda_up, inputs.lambda_down
    color[4, 4] = mu_c/v
    color_poles = v * sequential_poles(color, 2)
    color_no_spurion = color.copy()
    color_no_spurion[3, 3] = color_no_spurion[4, 4] = 0.
    pdet = abs(inputs.lambda_up*inputs.lambda_down - mu_h*mu_c/v**2)
    amplitude = mu_c * N / (v * pdet)
    assert np.isclose(weak_poles[-1], inputs.soft_scale, rtol=2e-8)
    assert np.isclose(np.prod(color_poles)/np.prod(weak_poles[:3]),
                      pdet*v*v*inputs.soft_scale/mu_h)
    assert np.max(abs(np.linalg.inv(color_no_spurion)[3, :3])) < 1e-9
    assert np.min(np.linalg.svd(color_no_spurion, compute_uv=False)) > 1e-8
    assert np.allclose(np.linalg.inv(color)[3, :3], -mu_c/v*null/pdet, rtol=2e-8)
    sequential_difference = max(np.max(abs(weak_poles/(v*np.linalg.svd(weak, compute_uv=False))-1)),
                                np.max(abs(color_poles/(v*np.linalg.svd(color, compute_uv=False))-1)))
    assert sequential_difference < 1e-4
    out = [Threshold("C charged singlet pair", mu_c, SINGLET),
           Threshold("E charged singlet pair", m_e, SINGLET),
           Threshold("E color pair", m_e, TRIPLET)]
    out.extend(Threshold("heavy weak Higgs pair", w, DOUBLE) for w in weak_poles[:3])
    out.extend(Threshold("color Higgs pair", t, TRIPLET) for t in color_poles)
    return out, {
        "N": N, "common_spurion_s_GeV": mu_h, "mu_C_GeV": mu_c, "m_E_GeV": m_e,
        "weak_Higgs_poles_GeV": weak_poles.tolist(), "color_Higgs_poles_GeV": color_poles.tolist(),
        "D5_amplitude_relative_to_same_Yukawas_and_triplet_at_v": amplitude,
        "D5_effective_mass_GeV": v/amplitude,
        "min_original_preon_mediator_GeV": min_mediator,
        "USp6_parent_holomorphic_scale_GeV": parent,
        "confinement_GeV": confinement.tolist(),
        "heavy_color_to_heavy_weak_determinant_ratio_in_v2": pdet*inputs.soft_scale/mu_h,
        "sequential_vs_combined_max_relative_pole_difference": sequential_difference,
    }


def link_spectrum(v, g5, g4, inputs):
    lam, r = inputs.lambda_link, inputs.r
    zeta = inputs.zeta if inputs.new_fields else 0.
    ma = inputs.adjoint_mass
    dx = r*v
    ds = zeta*v*v/ma
    mx = lam*v/r
    mq = lam*dx/4 + (2/5)*zeta*ds
    x0 = np.array([-dx/4]*3 + [3*dx/4])
    sigma0 = np.array([-2*ds/5]*3 + [3*ds/5]*2)
    projector_4 = np.array([1/4]*3+[-3/4])
    projector_5 = np.array([2/5]*3+[-3/5]*2)
    assert np.max(abs((mx*x0 + lam*v*v*projector_4)/v**2)) < 1e-12
    assert np.max(abs((ma*sigma0 + zeta*v*v*projector_5)/v**2)) < 1e-12
    assert abs((mq + lam*x0[0] + zeta*sigma0[0])/v) < 1e-12

    octet = np.array([[0., sqrt(2)*lam, sqrt(2)*zeta],
                      [sqrt(2)*lam, mx/v, 0.], [sqrt(2)*zeta, 0., ma/v]])
    if not inputs.new_fields:
        octet = octet[:2, :2]
    octet_masses = abs(np.linalg.eigvalsh(octet))*v
    for lower, mixed, upper, delta in ((lam*dx, lam*v, mx, dx), (zeta*ds, zeta*v, ma, ds)):
        mass_block = np.array([[lower, mixed], [mixed, upper]])/v
        if mixed:
            assert np.isclose(np.linalg.det(mass_block), 0, atol=1e-12)
            assert np.allclose(mass_block @ np.array([v, -delta]), 0, atol=1e-12*v)
            assert np.isclose(np.linalg.svd(mass_block, compute_uv=False)[0], (lower+upper)/v)

    out = [Threshold("link color octet", m, OCTET) for m in octet_masses]
    out.extend([
        Threshold("link weak doublet pair", lam*dx + zeta*ds, DOUBLE),
        Threshold("auxiliary physical color pair with Y=4/3", lam*dx + mx, X4),
        Threshold("diagonal color relative massive vector", v*sqrt(2*(g5*g5+g4*g4)), OCTET, vector=True),
        Threshold("auxiliary broken Y=4/3 massive vector pair", g4*sqrt(v*v+dx*dx), X4, vector=True),
        Threshold("SU5 leptoquark massive vector pair", g5*sqrt(v*v+ds*ds), X5, vector=True)])
    if inputs.new_fields:
        out.extend([Threshold("visible adjoint weak triplet", ma, SU2_ADJOINT),
                    Threshold("physical link and visible adjoint Y=5/6 pair", ma+zeta*ds, X5)])
    return out, {"mQ_GeV": mq, "mX_GeV": mx, "X_split_GeV": dx,
                 "Sigma_split_GeV": ds, "SU5_matter_tree_g2_over_MX5_squared_GeV^-2": 1/(v*v+ds*ds)}


def spectator_data(v, inputs):
    ds = inputs.zeta*v*v/inputs.adjoint_mass
    split = inputs.eta*ds
    light = inputs.quark_double_mass
    m10 = light - inputs.eta*ds/5
    up, charged = abs(light-split), abs(light+split)
    states = [Threshold("extra vectorlike Q", light, QUARK_DOUBLE),
              Threshold("extra vectorlike U", up, UP_SINGLE),
              Threshold("extra vectorlike charged singlet", charged, SINGLET)]
    return states, {"m10_Wilson_GeV": m10, "linked_split_GeV": split,
                    "light_to_linked_split": light/split,
                    "M_Q_GeV": light, "M_U_GeV": up, "M_Eprime_GeV": charged}


def preon_boundaries(scales):
    three = (Rep(3,1,1/3,1), Rep(1,2,1/2,1))
    ten = (Rep(3,2,1/6,1), Rep(3,1,2/3,1), Rep(1,1,1,1))
    out = []
    for scale in scales:
        out.extend(Threshold("two electric 5 preons", scale, rep, 2) for rep in three)
        out.extend(Threshold("remove composite Higgs 5", scale, rep, -1) for rep in three)
        out.extend(Threshold("remove composite family 10", scale, rep, -1) for rep in ten)
    return out


def total_spectrum(v, g5, g4, inputs):
    higgs, notes = higgs_spectrum(v, inputs)
    link, gauge_breaking = link_spectrum(v, g5, g4, inputs)
    spectator, spectator_notes = spectator_data(v, inputs) if inputs.new_fields else ([], {})
    preon = preon_boundaries(notes["confinement_GeV"])
    all_states = higgs + link + spectator + preon
    b05 = -4 if inputs.new_fields else 4
    expected_b = -np.array([b05+8/5, float(b05), b05+1])
    assert np.allclose(MSSM+sum((x.beta()[0] for x in all_states), np.zeros(3)), expected_b)
    return all_states, {"higgs": notes, "rank3": gauge_breaking, "spectator": spectator_notes}


def projected_match(v, g5, g4, inputs, two_loop, top_trace=0.):
    all_states, physical = total_spectrum(v, g5, g4, inputs)
    a = measured_boundary(inputs, two_loop)
    if not two_loop:
        a -= MSSM * log(v/inputs.soft_scale)/(2*pi)
        for item in all_states:
            a += item.beta()[0] * log(item.mass/v)/(2*pi)
        return a, physical, all_states

    # At one loop use the vector matching coefficient for every physical massive
    # vector. On the upper side of a widely separated gauge breaking one would
    # instead run the partially broken gauge theory, as done analytically in SCIENCE.
    low = inputs.soft_scale
    light = [item for item in all_states if not item.vector and item.mass < v]
    high_points = sorted({v} | {item.mass for item in light if item.mass > low})
    for high in high_points:
        b, B = MSSM.copy(), MSSM_2.copy()
        for item in light:
            if item.mass <= low:
                db, dB = item.beta()
                b += db
                B += dB
        source = TOP * top_trace if low < min(physical["higgs"]["confinement_GeV"]) else np.zeros(3)
        a = run_interval(a, low, high, b, B, source)
        low = high
    for item in all_states:
        if item.vector or item.mass >= v:
            a += item.beta()[0] * log(item.mass/v)/(2*pi)
    return a, physical, all_states


def solve_point(inputs, two_loop, top_trace=0., correction=(0., 0.)):
    def equation(log_coordinates):
        v, g5, g4 = np.exp(log_coordinates)
        a, _, _ = projected_match(v, g5, g4, inputs, two_loop, top_trace)
        return np.array([D@a+correction[0], K@a+correction[1]-4*pi/g4**2,
                         a[1]-4*pi/g5**2])

    sol = root(equation, np.log([6e16, 1.15, 2.]), tol=3e-10)
    assert sol.success and np.max(abs(equation(sol.x))) < 2e-7, (sol.message, equation(sol.x))
    v, g5, g4 = np.exp(sol.x)
    a, physical, thresholds = projected_match(v, g5, g4, inputs, two_loop, top_trace)
    a5, a4 = 4*pi/g5**2, 4*pi/g4**2
    return {
        "v_GeV": v, "g5_full_DR_at_v": g5, "g4_full_DR_at_v": g4,
        "inverse_parent5_full": a5, "inverse_parent4": a4,
        "inverse_IR_running_with_full_one_loop_thresholds": a.tolist(),
        "residual": equation(sol.x).tolist(),
        "physical": physical,
        "poles": [{"name": item.name, "mass_GeV": item.mass,
                   "delta_b": item.beta()[0].tolist()} for item in thresholds if item.multiplicity > 0],
    }


def check_minimal_formula_and_bound():
    inp = replace(Inputs(), new_fields=False, lambda_link=1., lambda_up=.5, lambda_down=.5,
                  kappa_c=1., kappa_e=1., comp_multiplier=1., lift_yukawa=1.)
    mu0 = inp.soft_scale
    a0 = measured_boundary(inp, False)
    g5, g4 = .75, 2.

    def after_D(r):
        local = replace(inp, r=r)
        def d_eq(logv):
            a, _, _ = projected_match(exp(logv), g5, g4, local, False)
            return D@a
        v = exp(brentq(d_eq, log(1e12), log(1e18), xtol=1e-13))
        a, info, spec = projected_match(v, g5, g4, local, False)
        h = info["higgs"]
        link, _ = link_spectrum(v, g5, g4, local)
        linksum = sum((m.beta()[0]*log(m.mass/v) for m in link), np.zeros(3))
        d_link = (-18/5*log(local.lambda_link*r) - 48/5*log(g4)
                  + 24/5*log(g5*g5+g4*g4) - 36/5*log(g5))
        k_link = (24/5*log(local.lambda_link) - 16/5*log(r) -26/5*log(g4)
                  -7/5*log(g5*g5+g4*g4)-2/5*log(g5))
        assert abs(D@linksum-d_link) < 1e-10 and abs(K@linksum-k_link) < 1e-10
        k_closed = (2*pi*(K@a0-7/66*(D@a0))
                    +8/11*log(h["heavy_color_to_heavy_weak_determinant_ratio_in_v2"])
                    +3/11*log(h["mu_C_GeV"]/mu0)+log(h["m_E_GeV"]/mu0)
                    +57/11*log(local.lambda_link)-31/11*log(r)-46/11*log(g4)
                    -21/11*log(g5*g5+g4*g4)+4/11*log(g5))
        assert abs(2*pi*(K@a)-k_closed) < 5e-10
        return v, 2*pi*(K@a)

    v, k0 = after_D(1.)
    checks = []
    for r in [.01,.1,1.,10.,100.]:
        vr, naive = after_D(r)
        # In the r<<1 separated branch X is a full SU(4) adjoint above Higgsing.
        # In the r>>1 branch evaluate SU(4) at its own high breaking scale.
        effective = naive + (4*log(r) if r < 1 else log(r))
        expected = k0 + (13/11*log(r) if r < 1 else -20/11*log(r))
        assert abs(effective-expected) < 1e-9
        assert abs(log(vr/v)+3/11*log(r)) < 1e-9
        checks.append({"r": r, "v_GeV": vr, "formal_inverse_A4": naive/(2*pi),
                       "stage_corrected_inverse_A4_leading_log": effective/(2*pi)})

    def gap_at_g4(g):
        a, _, _ = projected_match(v, g5, g, inp, False)
        # Eliminate D by the exact linear dependence on log(v) at this order.
        return K@a - 7/66*(D@a) - 4*pi/g**2

    optimum = minimize_scalar(lambda x: -gap_at_g4(x), bounds=(.3, 6.), method="bounded")
    assert -optimum.fun < -7
    return {"r_scan_at_g5_075_g4_2": checks, "g4_at_formal_best_fit_fixed_g5": optimum.x,
            "maximum_formal_gap_A4_minus_required": -optimum.fun,
            "note": "r-scan entries test leading-log signs at fixed bounded couplings, not matched solutions"}


def uv_gauge_diagnostic(point, inputs):
    """Gauge-only DR running above the common link, with unbroken parent fields."""
    v = point["v_GeV"]
    ma = inputs.adjoint_mass
    a5 = point["inverse_parent5_full"] - 5/(2*pi)*log(ma/v)
    a4 = point["inverse_parent4"]
    start = np.array([a5, a4])
    below = np.array([[138.8, 30.], [48., 108.5]])
    above = below.copy()
    above[0,0] += 150.
    at_messenger = run_interval(start, v, ma, np.array([-1., -1.]), below)
    at_reference = run_interval(at_messenger, ma, 1e18, np.array([4., -1.]), above)
    return {"inverse_5_4_below_messenger_formal_at_v": start.tolist(),
            "inverse_5_4_at_messenger": at_messenger.tolist(),
            "inverse_5_4_at_1e18": at_reference.tolist(),
            "approximation": "illustrative gauge-only two-loop, centered link thresholds, no USp cross term"}


def main():
    params = Inputs()
    charge = {}
    for label, rep in SPECTRUM_NAMES.items():
        b, _ = rep.beta()
        charge[label] = {"b": b.tolist(), "D": D@b, "K": K@b}
    new_b = [r.beta()[0] for r in [QUARK_DOUBLE, UP_SINGLE, SINGLET]]
    assert np.allclose(sum(new_b, np.zeros(3)), np.array([3,3,3]))
    assert np.isclose(D @ MSSM, 12) and np.isclose(K @ MSSM, 0)

    minimal = check_minimal_formula_and_bound()
    one = solve_point(params, False)
    two = solve_point(params, True)
    assert all(point["inverse_parent4"] > 2 and point["v_GeV"] > 3e16 for point in (one,two))
    assert all(point["physical"]["higgs"]["D5_amplitude_relative_to_same_Yukawas_and_triplet_at_v"] < 2e-6
               for point in (one,two))
    assert all(point["physical"]["spectator"]["light_to_linked_split"] < 1e-10 for point in (one,two))
    checks = {}
    alterations = [("alpha_s low", replace(params, alpha_s=.1147), 0., (0.,0.)),
                   ("alpha_s high", replace(params, alpha_s=.1200), 0., (0.,0.)),
                   ("fixed up Yukawa squared trace 3", params, 3., (0.,0.)),
                   ("unmatched inverse-coupling shifts", params, 0., (-.5,-.5))]
    for name, scenario, trace, correction in alterations:
        point = solve_point(scenario, True, trace, correction)
        assert point["inverse_parent4"] > 2 and point["v_GeV"] > 3e16
        checks[name] = {k: point[k] for k in ("v_GeV", "inverse_parent4", "inverse_parent5_full")}
    result = {"inputs": vars(params), "b_and_differential_charge_table": charge,
              "minimal_model": minimal, "extended_one_loop": one,
              "extended_gauge_only_two_loop": two, "stability_checks": checks,
              "higher_parent_gauge_diagnostic": uv_gauge_diagnostic(two, params),
              "anomaly": {"MSSM_D_Su3_index_mod2": 3%2, "with_E_color_pair_mod2": (3+1)%2,
                          "new_D_even_visible_content_preserves_D_gauge_indices": True},
              "one_loop_UV_b0_above_messenger_USp6_SU5_SU4": [2,-4,1]}
    text = json.dumps(result, indent=2, sort_keys=True, default=float) + "\n"
    Path(__file__).with_name("results.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
