"""Replay exact spherical hedgehog backreaction, real wall times, and detuning."""

import json
from math import pi

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import j0, j1, roots_legendre, y0, y1


R_IN = 1.0
R_OUT = 1.6
Z_IN = R_IN**2 / 2
Z_OUT = R_OUT**2 / 2
L_AREA = Z_OUT - Z_IN
G = 0.1
K_IN = 0.36
WALL_D = 0.08
GAMMA = 2 * G


def unit_quadrature(order):
    points, weights = roots_legendre(order)
    return (points + 1) / 2, weights / 2


def modes(k, z):
    z = np.atleast_1d(z)
    point = k[:, None] * z
    ja = j0(k * Z_IN)[:, None]
    ya = y0(k * Z_IN)[:, None]
    radial = ja * y0(point) - ya * j0(point)
    derivative = k[:, None] * (-ja * y1(point) + ya * j1(point))
    return np.sqrt(z) * radial, np.sqrt(z) * derivative + radial / (2 * np.sqrt(z))


class Radiation:
    def __init__(self):
        uq, wq = unit_quadrature(180)
        self.uq, self.wq = uq, wq
        self.zq = Z_IN + L_AREA * uq
        self.wavenumbers = np.asarray([self.eigenvalue(n) for n in (1, 2, 4)])
        f, _ = modes(self.wavenumbers, self.zq)
        self.norms = np.sqrt(L_AREA * ((f*f) @ wq))
        self.amplitudes = np.array([0.01125, 0.00825, 0.006])
        self.phases = np.array([0.2, -0.31, 0.47])

    @staticmethod
    def eigenvalue(n):
        free = pi * n / L_AREA

        def determinant(k):
            return j0(k*Z_IN)*y0(k*Z_OUT) - y0(k*Z_IN)*j0(k*Z_OUT)

        lower = np.sqrt(free**2 - 1 / (4*Z_IN**2)) - 1e-10
        upper = np.sqrt(free**2 - 1 / (4*Z_OUT**2)) + 1e-10
        return brentq(determinant, lower, upper, xtol=1e-13)

    def fields(self, tau, z):
        k = self.wavenumbers
        f, fz = modes(k, z)
        r = np.sqrt(2*np.asarray(z))
        angle = k[:, None]*np.asarray(tau) + self.phases[:, None]
        scale = (self.amplitudes / self.norms)[:, None]
        amplitude = scale * np.cos(angle)
        velocity = -k[:, None] * scale * np.sin(angle)
        wave = np.sum(amplitude*f, axis=0)
        radial = np.sum(amplitude*fz, axis=0)
        rate = np.sum(velocity*f, axis=0)
        return wave/r, (radial-wave/r**2)/r, rate/r

    def log_k(self, tau, z):
        span = z-Z_IN
        nodes = Z_IN + span*self.uq
        _, yz, yt = self.fields(tau, nodes)
        return float(np.log(K_IN) - 4*pi*G*span*np.dot(self.wq, 2*nodes*(yz**2+yt**2)))

    def energy(self, tau):
        _, yz, yt = self.fields(tau, self.zq)
        return float(2*pi*L_AREA*np.dot(self.wq, 2*self.zq*(yz**2+yt**2)))

    def ray_focus(self, starting_time):
        _, yz, yt = self.fields(starting_time+self.zq-Z_IN, self.zq)
        return float(4*pi*G*L_AREA*np.dot(self.wq, 2*self.zq*(yz+yt)**2))


def boundary_geometry(energy):
    x = np.sqrt(K_IN / R_OUT) * np.exp(-G * energy)
    y = x - WALL_D
    mass = R_OUT * (1 - y*y / 2)
    clock_energy = np.sqrt(K_IN*R_OUT)/G * (-np.expm1(-G*energy))
    return x, y, mass, clock_energy


def nonlinear_solution():
    wave = Radiation()
    energy = 2*pi*np.sum((wave.wavenumbers*wave.amplitudes)**2)
    x, y, mass, clock_energy = boundary_geometry(energy)
    k_out = R_OUT*x*x
    time = np.linspace(0.0, 12.0, 61)
    changes = [np.exp(wave.log_k(t, 0.81)) for t in time]
    exact_ray = GAMMA * energy
    e_error = max(abs(wave.energy(t)-energy) for t in time)
    f_error = max(abs(wave.ray_focus(t)-exact_ray) for t in time)
    endpoint_error = max(abs(wave.log_k(t, Z_OUT)-np.log(k_out)) for t in time)
    assert e_error < 2e-12 and f_error < 2e-12 and endpoint_error < 2e-12
    assert max(changes)-min(changes) > 0.0003

    # Independently differentiate the reconstructed metric in both directions.
    first_order, angular = [], []
    h = 2e-4
    for t, z in ((0.13, 0.67), (0.43, 0.89), (1.1, 1.1)):
        center = wave.log_k(t, z)
        zr, zl = wave.log_k(t, z+h), wave.log_k(t, z-h)
        tr, tl = wave.log_k(t+h, z), wave.log_k(t-h, z)
        khere = np.exp(center)
        r = np.sqrt(2*z)
        _, yz, yt = wave.fields(t, z)
        first_order.extend([
            abs((zr-zl)/(2*h) + 4*pi*G*r*r*(yz[0]**2+yt[0]**2)),
            abs((tr-tl)/(2*h) + 8*pi*G*r*r*yz[0]*yt[0]),
        ])
        einstein = -r*khere/2 * ((zr+zl-tr-tl)/(h*h))
        actual = 4*pi*G*r*khere*(yt[0]**2-yz[0]**2)
        angular.append(abs(einstein-actual))
    assert max(first_order) < 2e-7 and max(angular) < 2e-7

    push_inner = []
    push_outer = []
    x_inner = np.sqrt(K_IN / R_IN)
    s_inner = (1-x_inner)/(4*pi*G*R_IN)
    s_outer = WALL_D/(4*pi*G*R_OUT)
    for t in np.linspace(0, 50, 301):
        _, yz, yt = wave.fields(t, np.array([Z_IN, Z_OUT]))
        assert max(abs(yt)) < 1e-13
        pressure_inner = (x_inner/2-1)/(8*pi*G*R_IN) + R_IN*x_inner*(R_IN*yz[0])**2/4
        pressure_outer = -s_outer/4 - R_OUT*x*(R_OUT*yz[1])**2/4
        push_inner.append(pressure_inner/s_inner)
        push_outer.append(pressure_outer/s_outer)
    # A rigorous uniform bound on the oscillations uses the sum of mode amplitudes.
    _, yx = modes(wave.wavenumbers, np.array([Z_IN,Z_OUT]))
    wall_radial_max = abs(yx).T @ (wave.amplitudes/wave.norms)
    p_inner_upper = (x_inner/2-1)/(8*pi*G*R_IN*s_inner) + R_IN*x_inner*wall_radial_max[0]**2/(4*s_inner)
    p_outer_lower = -1/4 - R_OUT*x*wall_radial_max[1]**2/(4*s_outer)
    assert max(abs(p_inner_upper), abs(p_outer_lower)) < 1
    assert abs((x_inner/2-1)/(8*pi*G*R_IN*s_inner)) < 1
    assert 0 < y < x and mass < R_OUT

    step = 1e-5
    _, _, m_hi, hb_hi = boundary_geometry(energy+step)
    _, _, m_lo, hb_lo = boundary_geometry(energy-step)
    derivative_b = (hb_hi-hb_lo)/(2*step)
    derivative_infinity = (m_hi-m_lo)/(2*step*G)
    assert abs(derivative_b-R_OUT*x) < 2e-9
    assert abs(derivative_infinity-R_OUT*x*y) < 2e-9
    quantum = []
    k0 = wave.wavenumbers[0]
    for total in (0.0, 2.0, 5.0, 10.0):
        delta = np.sqrt(K_IN*R_OUT)/G*np.exp(-G*total)*(-np.expm1(-G*k0))
        direct = boundary_geometry(total+k0)[3]-boundary_geometry(total)[3]
        assert abs(delta-direct) < 1e-12
        quantum.append({"area_energy_before": total, "outer_gap": round(float(delta), 10)})
    return {
        "wavenumbers": [round(float(k), 11) for k in wave.wavenumbers],
        "area_energy": round(float(energy), 12),
        "full_focusing": round(float(exact_ray), 12),
        "k_out": round(float(k_out), 12),
        "interior_k_range": [round(float(min(changes)), 10), round(float(max(changes)), 10)],
        "max_area_energy_error": round(e_error, 15),
        "max_null_focusing_error": round(f_error, 15),
        "max_endpoint_error": round(endpoint_error, 15),
        "max_first_constraint_difference": round(float(max(first_order)), 11),
        "max_angular_einstein_difference": round(float(max(angular)), 11),
        "sample_pressure_over_density_inner": [round(float(min(push_inner)), 10), round(float(max(push_inner)), 10)],
        "sample_pressure_over_density_outer": [round(float(min(push_outer)), 10), round(float(max(push_outer)), 10)],
        "all_time_inner_upper": round(float(p_inner_upper), 10),
        "all_time_outer_lower": round(float(p_outer_lower), 10),
        "reissner_nordstrom_geometric_mass": round(float(mass), 11),
        "outer_surface_energy": round(float(clock_energy), 11),
        "dH_b_dE": round(float(derivative_b), 10),
        "dADM_dE": round(float(derivative_infinity), 10),
        "timelike_area_energy_upper": round(float(np.log(np.sqrt(K_IN/R_OUT)/WALL_D)/G), 10),
        "reduced_quantum_example_hbar_one": quantum,
    }


def canonical_source_detuning():
    # Check the nonlinear initial acceleration in the actual c169 inverse potential.
    a, b, kappa = 1.0, 1.02, 0.36
    k = np.sqrt(61 / 16)

    def background(r):
        q = np.log(r / a)
        h = 0.8*np.cosh(k*q) - 1.2/k*np.sinh(k*q)
        hq = 0.8*k*np.sinh(k*q) - 1.2*np.cosh(k*q)
        phi_r = np.sqrt(-(1+2*hq/h)/(4*pi*G))/r
        return h*h, phi_r

    sample = 1.016
    record = []
    for amplitude in (0.16, 0.08, 0.04):
        def constraint(r, mass):
            q = (r-1.007) / 0.003
            w = amplitude**2 * np.exp(-2/(1-q*q)) if abs(q)<1 else 0.0
            c0, phi_r = background(r)
            return 2*pi*r*r*c0*w-4*pi*G*r*(phi_r**2+w)*mass

        solution = solve_ivp(constraint, (a, b), [0.0], max_step=0.00012, rtol=1e-11,
                             atol=1e-15, dense_output=True)
        c0, phi_r = background(sample)
        extra_mass = float(solution.sol(sample)[0])
        c = c0 - 2*G*extra_mass/sample
        vp = -2/(8*pi*G*sample**3*phi_r)
        lapse = kappa/(c*sample)
        drift = 8*pi*G*lapse*kappa*kappa*vp*vp*(1/c-1/c0)
        assert extra_mass > 0 and drift > 0
        record.append({"amplitude": amplitude, "added_hawking_mass": round(extra_mass, 13),
                       "second_time_derivative_of_alignment_gradient": round(float(drift), 13),
                       "rescaled_by_amplitude_squared": round(float(drift/amplitude**2), 10)})
    assert abs(record[-1]["rescaled_by_amplitude_squared"] / record[0]["rescaled_by_amplitude_squared"]-1) < 0.0005
    return record


def boundary_time_commutator():
    count = 160
    k = np.asarray([Radiation.eigenvalue(n) for n in range(1,count+1)])
    u, w = unit_quadrature(750)
    whole_profiles, _ = modes(k, Z_IN+L_AREA*u)
    norms = np.sqrt(L_AREA*((whole_profiles*whole_profiles) @ w))
    bump = np.exp(-1/(u*(1-u)))
    normalized_weights = (w*bump)/np.dot(w,bump)

    def projection(bounds):
        left, right = bounds
        basis, _ = modes(k, left+(right-left)*u)
        return (basis @ normalized_weights)/norms

    products = projection((0.62, 0.72)) * projection((1.03,1.15))
    vacuum_speed = np.sqrt(R_OUT*K_IN)
    freqs = vacuum_speed/G * (-np.expm1(-G*k))
    slope = float(np.dot(products / k, freqs)/(4*pi))
    asymptotic = float(-vacuum_speed*np.dot(products,k)/(8*pi))
    direct = []
    for t in (0.05, 0.10, 0.20):
        boundary = float(np.dot(products / k, np.sin(freqs*t))/(4*pi))
        free = float(np.dot(products / k, np.sin(vacuum_speed*k*t))/(4*pi))
        direct.append({"outer_proper_time": t, "relational_commutator": round(boundary, 11),
                       "classical_cone_reference": round(free, 11)})
    weak_g = []
    for coupling in (0.02, 0.008, 0.003, 0.001):
        reduced = vacuum_speed/coupling*(-np.expm1(-coupling*k))
        weak_g.append(round(float(np.dot(products / k, reduced)/(4*pi*coupling)), 11))
    assert slope > 0 and all(x["relational_commutator"] > 0 for x in direct)
    assert max(abs(x["classical_cone_reference"]) for x in direct) < 1e-8
    assert abs(weak_g[-1]/asymptotic-1) < 0.003
    assert abs(np.dot(products[:120] / k[:120], freqs[:120])/(4*pi)-slope) < 2e-8
    return {"vacuum_cone_earliest_time": round(0.31/vacuum_speed, 10),
            "boundary_initial_derivative": round(slope, 11),
            "small_G_slope_theory": round(asymptotic, 11),
            "weak_G_rescaled_slopes": weak_g, "separated_observables": direct}


if __name__ == "__main__":
    print(json.dumps({
        "hedgehog": nonlinear_solution(),
        "canonical_source_breaking": canonical_source_detuning(),
        "boundary_time_commutator": boundary_time_commutator(),
    }, indent=2, sort_keys=True))
