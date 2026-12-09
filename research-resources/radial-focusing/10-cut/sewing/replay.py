"""Replay common-representation focusing, charge and conditional sewing."""
import json
from itertools import product

import numpy as np
from scipy.optimize import brentq
from scipy.special import jv, yv, roots_legendre
from scipy.linalg import expm
from scipy.integrate import solve_ivp

G = .02
HBAR = 1.0
VOLUME = 4 * np.pi
A, B = .5, 4.5
R_IN, R_OUT = 1.0, 3.0
FOCUS_MAX = .12
CHARGE = 1.0


def modes(count, points, weights):
    def determinant(wavenumber):
        return (jv(0, wavenumber * B) * yv(0, wavenumber * A)
                - yv(0, wavenumber * B) * jv(0, wavenumber * A))

    wavenumbers = []
    for n in range(1, count + 1):
        unperturbed = (np.pi * n / (B - A)) ** 2
        lower = np.sqrt(max(unperturbed - 1 / (4 * A ** 2), 1e-8))
        upper = np.sqrt(unperturbed - 1 / (4 * B ** 2))
        wavenumbers.append(brentq(determinant, lower, upper))
    k = np.array(wavenumbers)[:, None]
    root_z = np.sqrt(points)
    j_at_a = jv(0, k * A)
    y_at_a = yv(0, k * A)
    combination = yv(0, k * points) * j_at_a - jv(0, k * points) * y_at_a
    combination_prime = k * (jv(1, k * points) * y_at_a - yv(1, k * points) * j_at_a)
    global_norm = np.sqrt(np.sum(weights * (root_z * combination) ** 2, axis=1))[:, None]
    carrier = np.sqrt(HBAR / (2 * VOLUME * k)) * np.exp(1j * k * (points - A)) / global_norm
    x = carrier * root_z * combination
    g = carrier * root_z * (combination_prime + 1j * k * combination)
    return k.ravel(), x, g


def quadrature(lo, hi, order):
    nodes, weights = roots_legendre(order)
    return lo + (hi - lo) * (1 + nodes) / 2, (hi - lo) * weights / 2


def bump(points):
    center, radius = 1.65, .8
    coordinate = (points - center) / radius
    amplitude = np.zeros_like(coordinate)
    inside = np.abs(coordinate) < 1
    amplitude[inside] = np.exp(1 - 1 / (1 - coordinate[inside] ** 2))
    return amplitude


def monomial(basis, first, second):
    result = np.zeros((len(basis), len(basis)))
    index = {state: position for position, state in enumerate(basis)}
    for col, state in enumerate(basis):
        target = list(state)
        amplitude = 1.
        for creation, mode in (second, first):
            amplitude *= np.sqrt(target[mode] + creation)
            if amplitude == 0:
                break
            target[mode] += 2 * creation - 1
        if amplitude and tuple(target) in index:
            result[index[tuple(target)], col] += amplitude
    return result


def operators(energies, components):
    limits = np.floor(FOCUS_MAX / energies).astype(int)
    basis = [state for state in product(*(range(n + 1) for n in limits))
             if np.dot(state, energies) <= FOCUS_MAX + 1e-12]
    number = np.array([[monomial(basis, (1, i), (0, j))
                        for j in range(components)] for i in range(components)])
    annihilate_two = np.array([[monomial(basis, (0, i), (0, j))
                                for j in range(components)] for i in range(components)])
    return basis, number, annihilate_two


def radial_observables(x, g, weights, number, annihilate_two):
    size = len(x)
    focus_n = 8 * np.pi * G * ((g.conj() * weights) @ g.T)
    focus_b = 8 * np.pi * G * ((g * weights) @ g.T)

    A = np.zeros((2 * size, 2 * size), dtype=complex)
    B = np.zeros_like(A)
    for component in (slice(None, size), slice(size, None)):
        A[component, component] = focus_n
        B[component, component] = focus_b
    pair = np.einsum("ij,ijab->ab", B, annihilate_two)
    focus = np.einsum("ij,ijab->ab", A, number) + (pair + pair.conj().T) / 2

    # Kx can replace x' in the antisymmetric Noether current.
    left = slice(None, size)
    right = slice(size, None)
    charge_n = VOLUME * CHARGE * ((x.conj() * weights) @ g.T -
                                  (g.conj() * weights) @ x.T)
    charge_b = VOLUME * CHARGE * ((x * weights) @ g.T - (g * weights) @ x.T)
    A[:] = 0
    B[:] = 0
    A[left, right] = charge_n
    A[right, left] = charge_n.conj().T
    B[left, right] = charge_b
    B[right, left] = charge_b.T
    pair = np.einsum("ij,ijab->ab", B, annihilate_two)
    flux = np.einsum("ij,ijab->ab", A, number) + (pair + pair.conj().T) / 2
    return focus, flux


def norm(matrix):
    return float(np.linalg.norm(matrix, ord=2))


def run():
    points, weights = quadrature(A, B, 1450)
    k, x, g = modes(384, points, weights)
    energy = 8 * np.pi * G * HBAR * k / VOLUME
    bump_weight = weights * bump(points)
    pairs = 8 * np.pi * G * ((g * bump_weight) @ g.T)
    scalar_norm = np.sqrt(HBAR / (2 * VOLUME))
    asymptote = (8 * np.pi * G * scalar_norm * np.sqrt(2 / (B - A)) / (4j) *
                 np.sum(bump_weight * g[0] / points))
    asymptote_test = pairs[:, 0] * np.sqrt(k)
    positions = np.array([31, 63, 127, 255, 383])
    row_square = np.cumsum(abs(pairs[:, 0]) ** 2)
    pair_sum = abs(pairs) ** 2 / (energy[:, None] + energy[None, :])
    paired_prefix = [float(np.sum(pair_sum[: n + 1, : n + 1])) for n in positions]

    # A smooth positive profile with mismatched endpoint values has linear
    # negative energy along a vacuum plus comparably high two-particle band.
    ramp_weights = weights * (.2 + (points - A) / (B - A))
    ramp_pairs = 8 * np.pi * G * ((g * ramp_weights) @ g.T)
    ramp_numbers = 8 * np.pi * G * ((g.conj() * ramp_weights) @ g.T)
    band_sizes = [16, 32, 64, 128]
    ramp_trial_energies = []
    ramp_pair_relative_errors = []
    for low in band_sizes:
        block = slice(low - 1, 2 * low)
        pair_block = ramp_pairs[block, block]
        pair_norm = np.linalg.norm(pair_block)
        pair_state = pair_block.conj() / pair_norm
        two_particle_energy = 2 * np.einsum("ij,im,jm->", ramp_numbers[block, block],
                                             pair_state.conj(), pair_state).real
        vacuum_coupling = pair_norm / np.sqrt(2.)
        lowest_trial = (two_particle_energy -
                        np.hypot(two_particle_energy, 2 * vacuum_coupling)) / 2
        wave = k[block]
        band_prediction = (4 * np.pi * G * HBAR / (1j * VOLUME * (B - A))
                           * np.sqrt(wave[:, None] * wave[None, :])
                           / (wave[:, None] + wave[None, :]))
        ramp_trial_energies.append(float(lowest_trial))
        ramp_pair_relative_errors.append(float(np.linalg.norm(pair_block - band_prediction)
                                               / np.linalg.norm(band_prediction)))

    active = np.count_nonzero(energy <= FOCUS_MAX)
    basis, number, annihilate_two = operators(np.tile(energy[:active], 2), active * 2)
    full, full_charge = radial_observables(x[:active], g[:active], weights, number, annihilate_two)
    first, first_charge = radial_observables(x[:active], g[:active],
                                             weights * (.1 + .8 * bump(points)),
                                             number, annihilate_two)
    second, second_charge = radial_observables(x[:active], g[:active],
                                                weights * (.9 - .8 * bump(points)),
                                                number, annihilate_two)
    exact_f = np.diag(np.array(basis) @ np.tile(energy[:active], 2))
    # Q has integer eigenvalues in units of the matter charge quantum.
    total_charge_integer_error = max(abs(np.linalg.eigvalsh(full_charge)
                                         - np.rint(np.linalg.eigvalsh(full_charge))))
    exact_semigroup = expm(-exact_f)
    orders = [1, 2, 4, 8, 16, 32, 64]
    trotter = [norm(np.linalg.matrix_power(expm(-first / n) @ expm(-second / n), n)
                    - exact_semigroup) for n in orders]

    # Integrate the positive sandwich ordering of the transverse source.
    radial_points, radial_weights = quadrature(R_IN, R_OUT, 36)
    ident = np.eye(len(basis))
    clock = np.zeros_like(full)
    signed_source = {m: np.zeros_like(full) for m in (0, 2, 8, 20, 80)}

    def prefix_matrices(radius):
        prefix_z = radius ** 2 / 2
        local, local_weights = quadrature(A, prefix_z, 48)
        combination = np.r_[points, local]
        normalize = np.r_[weights, np.zeros_like(local_weights)]
        _, px, pg = modes(active, combination, normalize)
        return radial_observables(px[:, len(points):], pg[:, len(points):], local_weights,
                                  number, annihilate_two)

    for radius, radial_weight in zip(radial_points, radial_weights):
        prefocusing, prefixcharge = prefix_matrices(radius)
        dressing = expm(prefocusing / 2)
        clock += radial_weight * dressing @ dressing
        for m, result in signed_source.items():
            flux = HBAR * m * ident - full_charge + prefixcharge
            source = -ident / 2 + G / (8 * np.pi * radius ** 2) * flux @ flux
            result += radial_weight * dressing @ source @ dressing

    cut, _ = prefix_matrices(1.8)
    after, _ = prefix_matrices(2.6)
    local_after_cut = after - cut

    def interaction_picture(s, flattened):
        return (expm(-s * cut) @ local_after_cut @ expm(s * cut)
                @ flattened.reshape(cut.shape)).ravel()

    ordered_rhs = solve_ivp(interaction_picture, (0, 1), ident.astype(complex).ravel(),
                            rtol=1e-11, atol=1e-13)
    ordered_transfer = expm(cut) @ ordered_rhs.y[:, -1].reshape(cut.shape)
    ordered_error = norm(expm(after) - ordered_transfer)
    unordered_error = norm(expm(after) - expm(cut) @ expm(local_after_cut))

    assert abs(asymptote) > 1e-7
    assert abs(asymptote_test[-1] / asymptote - 1) < .01
    assert ramp_pair_relative_errors[-1] < ramp_pair_relative_errors[0] / 6
    assert ramp_trial_energies[-1] < 7 * ramp_trial_energies[0]
    assert norm(full - exact_f) < 1e-9
    assert norm(first + second - full) < 1e-9
    assert norm(first_charge + second_charge - full_charge) < 1e-9
    assert norm(first @ full_charge - full_charge @ first) < 1e-9
    assert norm(first @ second - second @ first) > 1e-5
    assert trotter[-1] < trotter[0] / 50
    assert min(np.linalg.eigvalsh(signed_source[20])) > min(np.linalg.eigvalsh(signed_source[0]))
    assert min(np.linalg.eigvalsh(signed_source[80])) > 0
    assert ordered_rhs.success and ordered_error < 1e-9 < unordered_error
    return {
        "focus_window": FOCUS_MAX,
        "focus_window_rank": len(basis),
        "active_radial_modes_per_species": int(active),
        "first_focusing_quanta": energy[:6].tolist(),
        "tested_mode_numbers": (positions + 1).tolist(),
        "scaled_pair_m1_real_imag": [[value.real, value.imag]
                                     for value in asymptote_test[positions]],
        "predicted_limit_real_imag": [asymptote.real, asymptote.imag],
        "unweighted_pair_row_partial_square": row_square[positions].tolist(),
        "inverse_energy_weighted_pair_partial_square": paired_prefix,
        "positive_ramp_band_lower_indices": band_sizes,
        "ramp_band_pair_relative_error": ramp_pair_relative_errors,
        "ramp_band_trial_minima": ramp_trial_energies,
        "complementary_focusing_sum_error": norm(first + second - full),
        "complementary_charge_sum_error": norm(first_charge + second_charge - full_charge),
        "total_charge_integer_spectrum_error": float(total_charge_integer_error),
        "focus_with_total_charge_commutator": norm(first @ full_charge - full_charge @ first),
        "complementary_focus_commutator": norm(first @ second - second @ first),
        "trotter_steps": orders,
        "trotter_errors": trotter,
        "conditional_clock_range": np.linalg.eigvalsh(clock)[[0, -1]].tolist(),
        "sharp_cut_ordered_transfer_error": ordered_error,
        "sharp_cut_naive_transfer_error": unordered_error,
        "transverse_source_min_by_rotor_sector": {
            m: float(min(np.linalg.eigvalsh(result))) for m, result in signed_source.items()
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
