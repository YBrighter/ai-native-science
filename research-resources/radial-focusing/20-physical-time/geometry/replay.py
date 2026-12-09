"""Deterministic replay of the positive-energy radial alignment examples."""

import json
from fractions import Fraction
from math import pi

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre


def rn_second_root(radius, mass, charge_squared, root):
    first = 2 * mass / radius**2 - 2 * charge_squared / radius**3
    second = -4 * mass / radius**3 + 6 * charge_squared / radius**4
    return second / (2 * root) - first**2 / (4 * root**3)


def rn_data():
    a = Fraction(1)
    b = Fraction(400, 361)
    charge = Fraction(20, 19)
    mass = Fraction(2683, 2888)
    outer_root = Fraction(499, 10000)
    exterior_mass = (b + a - b * outer_root**2) / 2
    cavity_outer_root = Fraction(19, 40)
    lapse = outer_root / cavity_outer_root
    assert charge**2 == a * b
    assert exterior_mass == Fraction(190000999, 180500000)
    assert exterior_mass > charge and b > exterior_mass and mass < charge
    assert 1 - 2 * exterior_mass / b + charge**2 / b**2 == outer_root**2
    potential_curvatures = []
    pressure_ratios = []
    eta = Fraction(19, 20)
    shells = [
        (a, 0, 0, Fraction(1), mass, b, Fraction(1, 2)),
        (b, mass, b, cavity_outer_root, exterior_mass, b, outer_root),
    ]
    for radius, mass_m, charge2_m, x, mass_p, charge2_p, y in shells:
        def tau_curvature(shell_mass, shell_charge2, root):
            return (shell_mass / radius**2 - shell_charge2 / radius**3) / root
        pressure_ratio = (
            radius * (tau_curvature(mass_p, charge2_p, y)
                      - tau_curvature(mass_m, charge2_m, x)) + y - x
        ) / (2 * (x - y))
        assert x > y > 0 and abs(pressure_ratio) < 1
        pressure_ratios.append(pressure_ratio)
        static_second = (
            rn_second_root(radius, mass_m, charge2_m, x)
            - rn_second_root(radius, mass_p, charge2_p, y)
        )
        fluid_second = 2 * (x - y) * (1 + pressure_ratio) * (1 + 2 * eta) / radius**2
        curvature = 2 * x * y * (fluid_second - static_second) / (x - y)
        assert curvature > 0
        potential_curvatures.append(curvature)
    assert pressure_ratios == [Fraction(-1239, 1444), Fraction(29519, 37924)]

    def optical_speed(radius):
        return float(lapse) * (1 - 2 * float(mass) / radius + float(b) / radius**2)
    def optical_derivative(radius):
        return float(lapse) * (2 * float(mass) / radius**2 - 2 * float(b) / radius**3)
    endpoint = lapse * (a + b - 2 * mass)
    return {
        "pressure_over_density": [str(value) for value in pressure_ratios],
        "radial_effective_curvatures": [float(value) for value in potential_curvatures],
        "equal_endpoint_rF": str(endpoint),
        "minimum_rF": float(lapse) * (2 * np.sqrt(float(b)) - 2 * float(mass)),
        "exterior_mass_minus_charge": float(exterior_mass - charge),
        "wall_eos_dP_dsigma": float(eta),
    }, float(a), float(b), optical_speed, optical_derivative


def canonical_scalar_data():
    a, b = 1.0, 51 / 50
    k2 = 61 / 16
    k = np.sqrt(k2)
    q = np.linspace(0, np.log(b), 129)
    r = a * np.exp(q)
    x = (4 / 5) * np.cosh(k * q) - (6 / (5 * k)) * np.sinh(k * q)
    x_q = (4 * k / 5) * np.sinh(k * q) - (6 / 5) * np.cosh(k * q)
    x_qq = k2 * x
    C = x**2
    u_q = 2 * x_q / x
    u_qq = 2 * (x_qq / x - (x_q / x)**2)
    phi_q = np.sqrt(-(1 + u_q) / (4 * pi))
    phi_qq = -u_qq / (8 * pi * phi_q)
    V_background = 1 / (8 * pi * r**2)
    kinetic = C * phi_q**2 / (2 * r**2)
    density = kinetic + V_background
    pressure_radial = kinetic - V_background

    lapse_residual = -(1 + u_q) - 4 * pi * r**2 * (density + pressure_radial) / C
    density_residual = 1 - C - 2 * x * x_q - 8 * pi * r**2 * density
    scalar_residual = C * phi_qq / r**2 + 2 * V_background / phi_q
    assert np.min(np.minimum(density + pressure_radial, density - pressure_radial)) > 0
    residual = max(np.max(np.abs(values)) for values in
                   (lapse_residual, density_residual, scalar_residual))
    assert residual < 2e-14

    y_ext = 9 / 20
    kappa = b * x[-1] * y_ext
    pressure_inner = (-x[0] * u_q[0] / 2 - 1) / (2 * (1 - x[0]))
    pressure_outer = (1 / y_ext + y_ext + x[-1] * u_q[-1]) / (4 * (x[-1] - y_ext))
    assert abs(pressure_inner - 0.5) < 2e-15
    assert 0.19 < pressure_outer < 0.31
    assert 1 - x[0] > 0 and x[-1] - y_ext > 0

    def optical_speed(radius):
        return kappa / radius
    def optical_derivative(radius):
        return -kappa / radius**2
    return {
        "kappa_normalized_at_infinity": kappa,
        "range_C": [C.min(), C.max()],
        "range_u_q": [u_q.min(), u_q.max()],
        "minimum_density": density.min(),
        "shell_pressure_over_density": [pressure_inner, pressure_outer],
        "exterior_mass": 319 * b / 800,
        "einstein_and_scalar_max_residual": residual,
    }, a, b, optical_speed, optical_derivative


def optical_coordinate(a, b, speed, speed_derivative):
    length_z = (b**2 - a**2) / 2
    length_s = quad(lambda radius: 1 / speed(radius), a, b,
                    epsabs=1e-13, epsrel=1e-13)[0]
    optical = solve_ivp(lambda _u, radius: length_s * speed(radius),
                        (0.0, 1.0), [a], rtol=4e-14, atol=4e-14,
                        method="DOP853", dense_output=True)
    assert abs(optical.y[0, -1] - b) < 2e-12
    # The cubic spline caches a smooth, independently integrated optical radius.
    nodes = np.linspace(0, 1, 2049)
    radii = optical.sol(nodes)[0]
    radius = CubicSpline(nodes, radii)

    def phase(u):
        return (radius(u)**2 - a**2) / (2 * length_z)
    def phase_slope(u):
        return length_s * radius(u) * speed(radius(u)) / length_z
    def potential_s(u):
        r = radius(u)
        return length_s**2 * speed(r) * speed_derivative(r) / r
    def potential_z(u):
        z = a**2 / 2 + length_z * u
        return -length_z**2 / (4 * z**2)
    return length_s, length_z, phase, phase_slope, potential_s, potential_z


def shooting_modes(potential, count, points, quad_points, quad_weights):
    frequencies = []
    modes = []
    derivatives = []
    max_potential = max(abs(potential(np.linspace(0, 1, 1025))))
    for n in range(1, count + 1):
        def trajectory(frequency):
            # The eigenfunction with normalized initial slope frequency.
            return solve_ivp(
                lambda u, y: (y[1], (potential(u) - frequency**2) * y[0]),
                (0.0, 1.0), [0.0, frequency], method="DOP853", dense_output=True,
                rtol=7e-12, atol=4e-13,
            )
        low = np.sqrt(max(0.01, (pi * n)**2 - max_potential - 0.01))
        high = np.sqrt((pi * n)**2 + max_potential + 0.01)
        frequency = brentq(lambda value: trajectory(value).y[0, -1],
                           low, high, xtol=2e-12, rtol=4e-15)
        solution = trajectory(frequency)
        values, slopes = solution.sol(points)
        normalization = np.sqrt(np.dot(quad_weights, solution.sol(quad_points)[0]**2))
        factor = np.exp(-1j * frequency * points) / (normalization * np.sqrt(2 * frequency))
        frequencies.append(frequency)
        modes.append(factor * values)
        derivatives.append(factor * (slopes - 1j * frequency * values))
    return np.array(frequencies), np.array(modes), np.array(derivatives)


def comparison(a, b, speed, speed_derivative, count):
    length_s, length_z, phase, slope, potential_s, potential_z = optical_coordinate(
        a, b, speed, speed_derivative)
    nodes, weights = roots_legendre(max(240, 10 * count))
    nodes, weights = (nodes + 1) / 2, weights / 2
    f_s, g_s, g_s_prime = shooting_modes(potential_s, count, nodes, nodes, weights)
    f_z, g_z, g_z_prime = shooting_modes(potential_z, count, phase(nodes), nodes, weights)
    g_z_prime *= slope(nodes)
    # V_0 = 1 in the normalized test. The absolute symplectic coefficient is invariant.
    beta = (g_s * weights) @ g_z_prime.T - (g_s_prime * weights) @ g_z.T
    norm = (g_s * weights) @ g_s_prime.conj().T - (g_s_prime * weights) @ g_s.conj().T
    assert np.max(np.abs(norm - 1j * np.eye(count))) < 2e-8
    weights_modes = np.arange(1, count + 1)
    ab2 = np.abs(beta)**2
    return {
        "dimensionless_frequency_relative_difference":
            np.max(np.abs(f_s / f_z - 1)),
        "optical_length_midpoint_shapes": [float(phase(0.5)), 0.5],
        "phase_endpoint_slopes": [float(slope(0)), float(slope(1))],
        "max_beta": np.max(np.abs(beta)),
        "beta_frobenius_squared": np.sum(ab2),
        "energy_weighted_beta_squared":
            np.sum((weights_modes[:, None] + weights_modes[None, :]) * ab2),
        "count": count,
        "length_time": length_s,
        "area_length": length_z,
        "first_killing_frequencies": (f_s[:4] / length_s).tolist(),
        "first_area_frequencies": (f_z[:4] / length_z).tolist(),
    }


def circle_bands(a, b, speed, speed_derivative):
    _, _, phase, slope, _, _ = optical_coordinate(a, b, speed, speed_derivative)
    results = []
    for n0 in (16, 32, 64, 128, 256):
        nodes, weights = roots_legendre(12 * n0)
        nodes, weights = (nodes + 1) / 2, weights / 2
        labels = np.arange(n0, 2 * n0)
        first = np.exp(-2j * pi * np.outer(labels, nodes))
        second = np.exp(-2j * pi * np.outer(labels, phase(nodes)))
        beta = np.sqrt(labels[:, None] / labels[None, :]) * ((first * weights) @ second.T)
        results.append({
            "first_index": n0,
            "squared_frobenius": np.sum(np.abs(beta)**2),
            "energy_weighted_squared_frobenius": np.sum(
                (labels[:, None] + labels[None, :]) * np.abs(beta)**2),
        })
    d0, d1 = float(slope(0)), float(slope(1))
    return {"slopes": [d0, d1], "bands": results}


def main():
    rn, *rn_geometry = rn_data()
    exact, *exact_geometry = canonical_scalar_data()
    flat_geometry = [1.0, 3.0, lambda r: np.ones_like(r), lambda r: np.zeros_like(r)]
    comparisons = {
        "mismatched_flat": comparison(*flat_geometry, count=24),
        "endpoint_matched_RN": comparison(*rn_geometry, count=24),
        "fully_aligned_canonical_scalar": comparison(*exact_geometry, count=24),
    }
    flat = comparisons["mismatched_flat"]
    rn_frames = comparisons["endpoint_matched_RN"]
    aligned = comparisons["fully_aligned_canonical_scalar"]
    assert abs(flat["phase_endpoint_slopes"][0] - flat["phase_endpoint_slopes"][1]) > 0.9
    assert abs(rn_frames["phase_endpoint_slopes"][0]
               - rn_frames["phase_endpoint_slopes"][1]) < 1e-12
    assert 1e-6 < rn_frames["max_beta"] < flat["max_beta"]
    assert aligned["max_beta"] < 2e-9
    assert aligned["dimensionless_frequency_relative_difference"] < 5e-12
    assert abs(aligned["area_length"] / aligned["length_time"]
               - exact["kappa_normalized_at_infinity"]) < 1e-13

    flat_bands = circle_bands(*flat_geometry)
    rn_bands = circle_bands(*rn_geometry)
    assert flat_bands["bands"][-1]["squared_frobenius"] > 0.9 * flat_bands["bands"][0]["squared_frobenius"]
    assert rn_bands["bands"][-1]["squared_frobenius"] < 0.006 * rn_bands["bands"][0]["squared_frobenius"]
    return {
        "RN_geometry": rn,
        "exact_canonical_scalar_geometry": exact,
        "actual_modes": comparisons,
        "principal_circle_flat": flat_bands,
        "principal_circle_endpoint_RN": rn_bands,
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
