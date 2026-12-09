"""Numerical witnesses for the CT04 radial cut and the Bessel mode estimates."""

import json
from math import log, pi

import numpy as np
from scipy.optimize import brentq
from scipy.special import j0, y0


def seminorm(values):
    """Discrete witness for sum over m != 0 of |m| |f_hat(m)|^2."""
    size = len(values)
    frequencies = np.fft.fftfreq(size) * size
    coefficients = np.fft.fft(values) / size
    return float(np.sum(np.abs(frequencies) * np.abs(coefficients) ** 2))


def harmonic_profile(limit, size):
    frequencies = np.arange(1, limit + 1)
    harmonic_number = np.sum(1.0 / frequencies)
    coefficients = np.zeros(size // 2 + 1, dtype=complex)
    coefficients[0] = size
    coefficients[1 : limit + 1] = -size / (2 * harmonic_number * frequencies)
    return np.fft.irfft(coefficients, n=size), harmonic_number


def test_cut(cut, size):
    length = round(cut * size)
    rows = []
    for limit in (32, 128, 512, 2048, 8192):
        profile, harmonic_number = harmonic_profile(limit, length)
        embedded = np.zeros(size)
        embedded[:length] = profile
        local = seminorm(profile)
        whole = seminorm(embedded)
        assert abs(profile[0]) < 1e-13
        assert abs(local - 1 / (2 * harmonic_number)) < 2e-12

        # Center a capacity-one test at the internal cut and remove its
        # global-anchor value. Different Fourier phases leave its energy fixed.
        global_cosine_sum = 1 - harmonic_profile(limit, size)[0]
        centered = np.roll(global_cosine_sum, length)
        capacitance_test = (centered - centered[0]) / (1 - centered[0])
        expected_capacity = 1 / (2 * harmonic_number * (1 - centered[0]) ** 2)
        point_capacity_energy = seminorm(capacitance_test)
        assert abs(capacitance_test[0]) < 1e-13
        assert abs(capacitance_test[length] - 1) < 1e-13
        assert abs(point_capacity_energy - expected_capacity) < 3e-12
        assert abs(np.mean(embedded) - cut) < 3e-13

        rows.append(
            {
                "N": limit,
                "whole_seminorm_squared": round(whole, 11),
                "short_seminorm_squared": round(local, 11),
                "unit_cut_value_energy": round(point_capacity_energy, 11),
                "profile_l2_difference_from_step": round(
                    float(np.sqrt(np.mean((embedded - (np.arange(size) < length)) ** 2))),
                    11,
                ),
            }
        )

    slope = (
        rows[-1]["whole_seminorm_squared"] - rows[-2]["whole_seminorm_squared"]
    ) / log(4)
    exact = 1 / (3 * pi**2)
    assert abs(slope / exact - 1) < 0.20
    return {
        "relative_cut": cut,
        "grid": size,
        "rows": rows,
        "last_log_slope": round(slope, 11),
        "asymptotic_log_slope": round(exact, 11),
    }


def test_bessel_modes():
    lower, upper = 1.0, 4.0
    length = upper - lower
    size = 32768
    distance = np.arange(size) * length / size
    samples = lower + distance
    output = []

    def boundary(k):
        return j0(k * lower) * y0(k * upper) - y0(k * lower) * j0(k * upper)

    for n in (4, 8, 16, 32, 64, 128, 256, 512):
        free = n * pi / length
        k = brentq(
            boundary,
            np.sqrt(free**2 - 1 / (4 * lower**2)) - 1e-9,
            np.sqrt(free**2 - 1 / (4 * upper**2)) + 1e-9,
            xtol=1e-13,
        )
        shape = np.sqrt(samples) * (
            j0(k * lower) * y0(k * samples) - y0(k * lower) * j0(k * samples)
        )
        shape /= np.sqrt((length / size) * np.sum(shape**2))
        assert shape[1] > 0
        physical = np.exp(1j * k * distance) * shape / np.sqrt(2 * k)
        comparison = (
            np.exp(1j * free * distance) * np.sin(free * distance)
            / np.sqrt(length * free)
        )
        no_potential_check = np.exp(2j * free * distance) - 1
        assert np.linalg.norm(
            comparison - no_potential_check / (2j * np.sqrt(length * free))
        ) < 1e-10
        half_norm = np.sqrt(seminorm(physical - comparison))
        output.append(
            {
                "n": n,
                "n_times_wavenumber_shift": round(n * (k - free), 10),
                "n_times_half_norm_of_mode_difference": round(n * half_norm, 10),
                "n_power_3_over_2_times_l2_difference": round(
                    n**1.5 * np.sqrt((length / size) * np.sum(abs(physical - comparison)**2)),
                    10,
                ),
            }
        )
    assert max(r["n_times_half_norm_of_mode_difference"] for r in output) < 0.25
    assert abs(
        output[-1]["n_times_half_norm_of_mode_difference"] /
        output[-2]["n_times_half_norm_of_mode_difference"] - 1
    ) < 0.03
    return {"z_endpoints": [lower, upper], "grid": size, "rows": output}


def test_focusing_trace():
    # Set 8*pi*G/V0 = 1. Then each focusing quantum equals its Bessel k.
    left, cut, right = 1.0, 2.1, 4.0
    intervals = ((left, cut), (cut, right), (left, right))
    temperatures = [0.16, 0.08, 0.04, 0.02, 0.01]
    momenta_count = 4800
    momenta = []
    determinants = []
    for a, b in intervals:
        length = b - a
        free = np.arange(1, momenta_count + 1) * pi / length

        def boundary(k):
            return j0(k * a) * y0(k * b) - y0(k * a) * j0(k * b)

        actual = np.array(
            [
                brentq(
                    boundary,
                    np.sqrt(p**2 - 1 / (4 * a**2)) - 1e-9,
                    np.sqrt(p**2 - 1 / (4 * b**2)) + 1e-9,
                    xtol=1e-13,
                )
                for p in free
            ]
        )
        momenta.append(actual)
        determinant = float(np.exp(np.sum(np.log(free / actual))))
        exact_determinant = np.sqrt(length / (np.sqrt(a * b) * log(b / a)))
        wave_spacing = pi / length
        max_relative_defect = 1 / (4 * a**2 * wave_spacing**2)
        analytic_upper_tail = max_relative_defect / (
            2 * momenta_count * (1 - max_relative_defect / (momenta_count + 1) ** 2)
        )
        log_tail = log(exact_determinant / determinant)
        assert -1e-11 <= log_tail <= analytic_upper_tail + 1e-11
        determinants.append(
            {
                "endpoints": [a, b],
                "relative_inverse_square_root": round(determinant, 10),
                "closed_form": round(float(exact_determinant), 10),
                "log_tail": round(log_tail, 12),
                "log_tail_upper_bound": round(analytic_upper_tail, 12),
            }
        )

    predicted = np.sqrt(log(right / left) / (2 * cut * log(cut / left) * log(right / cut)))
    checks = []
    for beta in temperatures:
        individual = [-np.sum(np.log(-np.expm1(-beta * k))) for k in momenta]
        ratio_over_sqrt_beta = float(np.exp(individual[0] + individual[1] - individual[2]) / np.sqrt(beta))
        checks.append(
            {"beta": beta, "ratio_over_sqrt_beta": round(ratio_over_sqrt_beta, 10)}
        )
    assert abs(checks[-1]["ratio_over_sqrt_beta"] / predicted - 1) < 0.01
    return {
        "number_of_modes_per_interval": momenta_count,
        "relative_determinants": determinants,
        "trace_ratios": checks,
        "analytic_constant": round(float(predicted), 10),
    }


if __name__ == "__main__":
    report = {
        "flat_comparison": [test_cut(cut, 131072) for cut in (0.5, 0.375)],
        "physical_bessel": test_bessel_modes(),
        "focusing_trace": test_focusing_trace(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))
