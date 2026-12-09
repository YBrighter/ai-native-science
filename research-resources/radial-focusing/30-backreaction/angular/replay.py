"""Replay angular null-flux and high-angular Bogoliubov calculations."""

import json
from math import pi

import numpy as np
from scipy.fft import dct
from scipy.linalg import eigh
from scipy.special import roots_legendre


A = 1.0
B = 51 / 50
AREA_LENGTH = (B**2 - A**2) / 2
SOURCE_K = np.sqrt(61 / 16)
PHASE_BAND = (0.65, 2.15)


def optical_potentials(u):
    radius = np.sqrt(A**2 + 2 * AREA_LENGTH * u)
    log_radius = np.log(radius / A)
    root_c = (4 / 5) * np.cosh(SOURCE_K * log_radius) - (
        6 / (5 * SOURCE_K)
    ) * np.sinh(SOURCE_K * log_radius)
    radial = -AREA_LENGTH**2 / radius**4
    transverse = -radial / root_c**2
    return radial, transverse


def sine_matrix(cosine_coefficients, size):
    labels = np.arange(1, size + 1)
    differences = np.abs(labels[:, None] - labels[None, :])
    sums = labels[:, None] + labels[None, :]
    return cosine_coefficients[differences] - cosine_coefficients[sums]


def spectrum(angular_momentum, first, last, size):
    angular_eigenvalue = angular_momentum * (angular_momentum + 1)
    radial, transverse = optical_potentials(np.arange(8193) / 8192)
    potential = radial + angular_eigenvalue * transverse
    cosine_coefficients = dct(potential, type=1) / (2 * (len(potential) - 1))
    matrix = sine_matrix(cosine_coefficients, size)
    matrix[np.diag_indices(size)] += (pi * np.arange(1, size + 1)) ** 2
    squared, eigenvectors = eigh(matrix, subset_by_index=(first - 1, last - 1))
    endpoint_slopes = np.arange(1, size + 1) @ eigenvectors
    eigenvectors *= np.sign(endpoint_slopes)
    return np.sqrt(squared), eigenvectors


def mode_grid(frequencies, eigenvectors, nodes):
    wave_numbers = pi * np.arange(1, len(eigenvectors) + 1)
    arguments = np.outer(nodes, wave_numbers)
    standing = np.sin(arguments) @ eigenvectors
    derivative = (np.cos(arguments) * wave_numbers) @ eigenvectors
    factor = np.exp(-1j * np.outer(nodes, frequencies)) / np.sqrt(frequencies)
    return factor * standing, factor * (derivative - 1j * frequencies * standing)


def normalized_nodes(count):
    nodes, weights = roots_legendre(count)
    return (nodes + 1) / 2, weights / 2


def phase_coordinate(nodes):
    kernel_nodes, kernel_weights = normalized_nodes(32)
    points = np.outer(nodes, kernel_nodes)
    _, transverse = optical_potentials(points)
    integrated = nodes * (transverse @ kernel_weights)
    _, at_endpoint = optical_potentials(kernel_nodes)
    average = at_endpoint @ kernel_weights
    return integrated / average, average


def exact_row(angular_momentum, first, last, extra_modes):
    nodes, weights = normalized_nodes(max(300, 6 * last))
    radial_frequencies, eigenvectors = spectrum(0, 1, 1, 30)
    radial_mode, radial_derivative = mode_grid(radial_frequencies, eigenvectors, nodes)
    frequencies, eigenvectors = spectrum(angular_momentum, first, last, last + extra_modes)
    modes, _ = mode_grid(frequencies, eigenvectors, nodes)
    derivative_row = radial_derivative[:, 0] * weights
    row = -2 * derivative_row @ modes
    norm = -2 * np.sum(derivative_row * radial_mode[:, 0].conj())
    assert abs(norm - 1j) < 5e-11
    return frequencies, row


def high_angular_band(angular_momentum, average, limit):
    angular_eigenvalue = angular_momentum * (angular_momentum + 1)
    scale = angular_eigenvalue * average / (2 * pi)
    first = int(np.ceil(scale / PHASE_BAND[1]))
    last = int(np.floor(scale / PHASE_BAND[0]))
    assert first >= 1 and last >= first
    frequencies, row = exact_row(angular_momentum, first, last, 28)
    more_frequencies, more_row = exact_row(angular_momentum, first, last, 52)
    relative_spectrum_check = np.max(np.abs(frequencies / more_frequencies - 1))
    squared_sum = float(np.vdot(more_row, more_row).real)
    row_check = np.linalg.norm(row - more_row)
    assert relative_spectrum_check < 1e-9 and row_check < 1e-7
    return {
        "l": angular_momentum,
        "radial_band": [first, last],
        "radial_mode_count": last - first + 1,
        "fixed_row_squared_norm_in_band": squared_sum,
        "relative_deviation_from_limit": abs(squared_sum / limit - 1),
        "galerkin_relative_frequency_refinement": relative_spectrum_check,
        "galerkin_row_norm_refinement": row_check,
    }


def main():
    nodes, weights = normalized_nodes(360)
    phases, average = phase_coordinate(nodes)
    frequencies, eigenvectors = spectrum(0, 1, 1, 30)
    _, radial_derivative = mode_grid(frequencies, eigenvectors, nodes)
    phase_nodes, phase_weights = normalized_nodes(80)
    lower_phase, upper_phase = PHASE_BAND
    phase_width = upper_phase - lower_phase
    arguments = lower_phase + phase_width * phase_nodes
    overlap = (weights * radial_derivative[:, 0]) @ np.exp(-1j * np.outer(phases, arguments))
    band_limit = np.dot(phase_weights, abs(overlap)**2 / arguments) * phase_width / pi
    assert band_limit > 0.01

    l_one_coefficients = []
    _, transverse = optical_potentials(nodes)
    for n in (1, 8, 32, 64):
        frequencies, eigenvectors = spectrum(1, n, n, n + 36)
        modes, _ = mode_grid(frequencies, eigenvectors, nodes)
        pair_coefficient = (weights * transverse) @ (modes[:, 0] ** 2)
        scaled = 4 * frequencies[0] * pair_coefficient / average
        l_one_coefficients.append({
            "n": n,
            "scaled_cross_energy_pair_coefficient": [scaled.real, scaled.imag],
        })
    assert abs(complex(*l_one_coefficients[-1]["scaled_cross_energy_pair_coefficient"]) + 1) < 1e-4

    bands = [high_angular_band(angular, average, band_limit)
             for angular in (320, 640, 960, 1600)]
    assert bands[-1]["relative_deviation_from_limit"] < 0.02
    assert bands[-1]["relative_deviation_from_limit"] < bands[0]["relative_deviation_from_limit"]
    print(json.dumps({
        "optical_angular_potential_average": average,
        "limiting_phase_band": PHASE_BAND,
        "fixed_first_focusing_row_squared_norm_band_limit": band_limit,
        "angular_bands": bands,
        "l_one_exact_killing_pair_test": l_one_coefficients,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
