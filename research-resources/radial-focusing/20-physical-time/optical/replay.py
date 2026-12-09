"""Spectral replay of the two actual radial potentials, with no random inputs."""

import json

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, eigvalsh
from scipy.special import roots_legendre


A, B, MASS, GRAVITY = 3.5, 5.0, 1.0, 1.0
BANDS = (16, 32, 64, 128)


def metric(radius, cosmological):
    f = 1 - 2 * MASS / radius - cosmological * radius**2 / 3
    radial_derivative = 2 * MASS / radius**2 - 2 * cosmological * radius / 3
    return f, radial_derivative


def modes(length, samples, weights, potential, dimension):
    """Dirichlet -D²+V by an orthonormal sine Galerkin basis."""
    free = np.pi * np.arange(1, dimension + 1) / length
    phases = samples[:, None] * free
    amplitude = np.sqrt(2 / length)
    basis = amplitude * np.sin(phases)
    matrix = np.diag(free**2) + (basis.T * (weights * potential)) @ basis
    eigvals, coeffs = eigh(matrix, subset_by_index=(0, 2 * BANDS[-1] - 1))
    orientations = np.where(free @ coeffs > 0, 1.0, -1.0)
    coeffs *= orientations
    return (
        np.sqrt(eigvals),
        basis @ coeffs,
        (amplitude * np.cos(phases) * free) @ coeffs,
        -(basis * free**2) @ coeffs,
    )


def shell(radius, cosmological, mass_minus, mass_plus):
    baseline = 1 - cosmological * radius**2 / 3
    left = np.sqrt(baseline - 2 * mass_minus / radius)
    right = np.sqrt(baseline - 2 * mass_plus / radius)
    sigma = (left - right) / (4 * np.pi * GRAVITY * radius)
    pressure_ratio = ((1 - cosmological * radius**2) / (left * right) - 1) / 4
    return {"energy_density": sigma, "pressure_over_energy": pressure_ratio}


def experiment(cosmological, dimension, quadrature_order):
    length = quad(lambda radius: 1 / metric(radius, cosmological)[0], A, B,
                  epsabs=1e-12, epsrel=1e-12)[0]
    x_node, x_quad = roots_legendre(quadrature_order)
    x_node = length * (1 + x_node) / 2
    x_quad *= length / 2
    orbit = solve_ivp(lambda _, radius: metric(radius, cosmological)[0],
                      (0, length), [A], method="DOP853", dense_output=True,
                      rtol=2e-13, atol=2e-14)
    radius = orbit.sol(x_node)[0]
    f, df = metric(radius, cosmological)
    potential = f * df / radius
    z_node = (radius**2 - A**2) / 2
    radial_map_derivative = radius * f
    z_quad = x_quad * radial_map_derivative
    dz = (B**2 - A**2) / 2

    omega, phi, derivative, second = modes(length, x_node, x_quad, potential, dimension)
    k, bessel, _, _ = modes(dz, z_node, z_quad, -radius**-4, dimension)
    phase = np.exp(-1j * np.outer(x_node, omega)) / np.sqrt(2 * omega)
    q = phase * phi
    dq = phase * (derivative - 1j * omega * phi)
    cylinder_bessel = np.exp(-1j * np.outer(z_node, k)) * bessel / np.sqrt(2 * k)
    beta = -2j * ((cylinder_bessel.T * x_quad) @ dq)
    physical_gradient = dq - (f / radius)[:, None] * q
    w = 1 / radial_map_derivative
    pair = 2 * GRAVITY * (physical_gradient.T * (x_quad * w)) @ physical_gradient
    number = 2 * GRAVITY * (physical_gradient.conj().T * (x_quad * w)) @ physical_gradient
    residual = second + (omega**2 - potential[:, None]) * phi
    magnitudes = np.sqrt(x_quad @ abs(residual)**2)
    normalized_residual = magnitudes / omega**2
    af, bf = A * metric(A, cosmological)[0], B * metric(B, cosmological)[0]
    endpoint_difference = 1 / bf - 1 / af
    balance = abs(endpoint_difference) < 1e-10
    if balance:
        def weight_derivative(radius):
            f, df = metric(radius, cosmological)
            return -(f + radius * df) / (radius**2 * f)

        endpoint_slope_difference = weight_derivative(B) - weight_derivative(A)
        weighted_integral = np.sum(x_quad * (1 / af - w) * (f / radius)**2)

    stats = []
    for start in BANDS:
        idx = slice(start - 1, 2 * start - 1)
        cut = 2 * start - 1
        block_pair = pair[idx, idx]
        band_omega = omega[idx]
        geometric_mean = np.sqrt(np.outer(band_omega, band_omega))
        frequency_sum = np.add.outer(band_omega, band_omega)
        if balance:
            boundary_pair = GRAVITY / (2 * length) * (
                weighted_integral / geometric_mean +
                endpoint_slope_difference * geometric_mean / frequency_sum**2)
        else:
            boundary_pair = (1j * GRAVITY / length) * endpoint_difference * (
                geometric_mean / frequency_sum)
        beta_square = abs(beta[:cut, :cut]) ** 2
        block_norm = np.linalg.norm(block_pair)
        max_number = eigvalsh(number[idx, idx], subset_by_index=(start - 1, start - 1))[0]
        epsilon = 0.005
        trial_bound = (2 * epsilon**2 * max_number - np.sqrt(2) * epsilon * block_norm
                       ) / (1 + epsilon**2)
        stats.append({
            "band": [start, 2 * start - 1],
            "pair_band_HS": block_norm,
            "pair_band_HS_over_start": block_norm / start,
            "pair_boundary_prediction_relative_error": (
                np.linalg.norm(block_pair - boundary_pair) / np.linalg.norm(boundary_pair)),
            "vacuum_two_particle_trial_upper_over_start": trial_bound / start,
            "beta_square_cutoff_norm": beta_square.sum(),
            "beta_Bessel_energy_weighted_square": (2 * GRAVITY * k[:cut, None] * beta_square).sum(),
            "beta_Killing_energy_weighted_square": (omega[None, :cut] * beta_square).sum(),
        })

    # First off-diagonal number elements witness failure of physical conservation.
    separation = 1
    mode_number = 120
    left, right = mode_number - 1, mode_number - 1 + separation
    number_scaled = number[left, right] / np.sqrt(omega[left] * omega[right])
    limit = 2 * GRAVITY / length * np.sum(
        x_quad * w * np.exp(-2j * np.pi * separation * x_node / length))

    summary = {
        "lambda": cosmological,
        "tortoise_length": length,
        "orbit_end_error": abs(orbit.y[0, -1] - B),
        "potential_min_max": [np.min(potential), np.max(potential)],
        "normalized_ODE_residual_max_first_48": np.max(normalized_residual[:48]),
        "r_f_endpoints": [af, bf],
        "ground_Killing_frequency": omega[0],
        "ground_focus_quantum_gap": 2 * GRAVITY * k[0],
        "first_Killing_frequency_shift_from_potential": omega[0] - np.pi / length,
        "high_offdiagonal_number_scaled_abs": abs(number_scaled),
        "offdiagonal_number_relative_limit_error": abs(number_scaled - limit) / abs(limit),
        "band_results": stats,
    }
    if balance:
        summary["balanced_pair_endpoint_slope_difference"] = endpoint_slope_difference
        summary["balanced_pair_weighted_integral"] = weighted_integral
        summary["shells"] = [shell(A, cosmological, 0.98, 1),
                              shell(B, cosmological, 1, 1.02)]
    return summary


def main():
    ordinary = experiment(0, 352, 1536)
    balanced = experiment(4 / 73, 352, 1536)
    balanced_refined = experiment(4 / 73, 416, 1792)
    ordinary_band = ordinary["band_results"][-1]
    balanced_band = balanced["band_results"][-1]
    refined_band = balanced_refined["band_results"][-1]
    energy_key = "beta_Bessel_energy_weighted_square"
    focus_consistency = abs(balanced_band[energy_key] - refined_band[energy_key])

    assert ordinary_band["pair_boundary_prediction_relative_error"] < 0.02
    assert ordinary_band["vacuum_two_particle_trial_upper_over_start"] < 0
    assert abs(balanced["r_f_endpoints"][1] - balanced["r_f_endpoints"][0]) < 1e-14
    assert balanced["potential_min_max"][0] < 0 < balanced["potential_min_max"][1]
    assert all(s["energy_density"] > 0 and abs(s["pressure_over_energy"]) < 1
               for s in balanced["shells"])
    assert balanced_band["pair_band_HS_over_start"] < ordinary_band["pair_band_HS_over_start"] / 20
    assert balanced_band["pair_boundary_prediction_relative_error"] < 0.02
    assert balanced_band[energy_key] - balanced["band_results"][-2][energy_key] < (
        balanced["band_results"][-2][energy_key] - balanced["band_results"][-3][energy_key])
    assert focus_consistency < 3e-7
    assert balanced["offdiagonal_number_relative_limit_error"] < 0.03
    assert balanced["orbit_end_error"] < 1e-10
    assert balanced["normalized_ODE_residual_max_first_48"] < 1e-6
    print(json.dumps({
        "Schwarzschild": ordinary,
        "Schwarzschild_de_Sitter_endpoint_balanced": balanced,
        "refinement_Bessel_weighted_beta_energy_absolute_difference": focus_consistency,
        "quadrature_and_basis": {"original": [1536, 352], "refined": [1792, 416]},
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
