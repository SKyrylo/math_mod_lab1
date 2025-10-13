from scipy import constants
import math
import numpy as np
from scipy.integrate import solve_ivp


MU_AIR = 0.0182


def get_vx0(v0, angle):
    return v0 * math.cos(angle)


def get_vy0(v0, angle):
    return v0 * math.sin(angle)


def get_t_highest(vy0):
    return vy0 / constants.g


def get_h(vy0):
    t_highest = get_t_highest(vy0)
    h = vy0 * t_highest - (constants.g * t_highest**2) / 2
    return h


def get_l(vy0, vx0):
    t_highest = get_t_highest(vy0)
    l = vx0 * 2 * t_highest
    return l



def get_y_no_resistance(x, v0, angle):
    part1 = math.tan(angle) * x
    part2 = (constants.g / (2*(v0**2)*math.cos(angle)**2)) * x**2
    return part1 - part2


def func_V(vx, vy, v0):
    Vx = vx / v0
    Vy = vy / v0
    V = math.sqrt(Vx**2 + Vy**2)
    return V


def calculate_a(R, v0, rho):
    return (9 * MU_AIR * v0) / (2 * R**2 * rho * constants.g)


def calculate_b(R, v0, rho):
    return (3 * 0.47 * 1.29 * v0**2) / (8 * R * rho * constants.g) # C ~ 0.47 for a round object


def trajectory_with_drag(alpha, a, b, t_max, n=1000):
    alpha = math.radians(alpha)
    vx0 = math.cos(alpha)
    vy0 = math.sin(alpha)
    y0 = [vx0, vy0, 0.0, 0.0] # [vx, vy, x, y]
    def rhs(t, y):
        vx, vy, _, _ = y
        v = math.sqrt(vx**2 + vy**2)
        dvx = np.sin(alpha)*(-a * vx - b * v * vx)
        dvy = np.sin(alpha)*(-1.0 - a * vy - b * v * vy)
        dx = vx/(2 * np.cos(alpha))
        12
        dy = 2*vy/np.sin(alpha)
        return [dvx, dvy, dx, dy]
    sol = solve_ivp(rhs, [0, t_max], y0, t_eval=np.linspace(0, t_max,
    n))
    _, _, xs, ys = sol.y[0], sol.y[1], sol.y[2], sol.y[3]
    mask = ys >= 0
    return xs[mask], ys[mask]


if __name__ == "__main__":
    print(calculate_b(0.8, 70, 8890))
