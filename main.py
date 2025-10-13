# Author: Svystun Kyrylo
# Date: 13.10.2025

import matplotlib.pyplot as plt
import numpy as np
import math
from object import Object
from utils import (
    get_y_no_resistance,
    get_h,
    get_l, 
    get_vx0, 
    get_vy0,
    get_t_highest,
    calculate_a,
    calculate_b,
    trajectory_with_drag
)


def main(object: Object, drag):
    # Calculate X and Y components of starting velocity
    vy0 = get_vy0(object.v0, object.angle)
    vx0 = get_vx0(object.v0, object.angle)

    # Calculate highest point, distance and time of highest point
    highest_point = get_h(vy0)
    distance = get_l(vy0, vx0)
    t_max = get_t_highest(vy0)
    
    # Get X and Y to convert to non-dimensional and plot later
    x = np.linspace(0, math.ceil(distance), math.ceil(distance)+1)
    y = np.array([get_y_no_resistance(el, object.v0, object.angle) for el in x])

    # Plot trajectory without including drag
    X = x/distance
    Y = y/highest_point
    plt.plot(X, Y, color='green', label="No drag included")

    # Get linear drag component (a)
    if drag[0] == None:
        a = calculate_a(object.R, object.v0, object.rho)
    else:
        a = drag[0]

    # Get quadratic drag component (b)
    if drag[1] == None:
        b = calculate_b(object.R, object.v0, object.rho)
    else:
        b = drag[1]

    # Plot trajectory under impact of only linear component
    xs, ys = trajectory_with_drag(alpha=object.angle, a=a, b=0, t_max=t_max)
    plt.plot(xs, ys, color='orange', label=f'Linear Drag (a~{round(a, 4)})', linestyle='-.')

    # Plot trajectory under impact of only quadratic component
    xs, ys = trajectory_with_drag(alpha=object.angle, a=0, b=b, t_max=t_max)
    plt.plot(xs, ys, color='blue', label=f'Quadratic Drag (b~{round(b, 4)})', linestyle=':')

    # Plot trajectory under impact of both components
    xs, ys = trajectory_with_drag(alpha=object.angle, a=a, b=b, t_max=t_max)
    plt.plot(xs, ys, color='red', label='Both Drag Components')

    plt.title("Flight Trajectories Of a Thrown Object")
    plt.ylabel("Y non-dimensional")
    plt.xlabel("X non-dimensional")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    radius = 0.07 # meters
    velocity = 60 # m/s
    angle = 45 # degrees
    object = Object(radius, velocity, angle, "steel")

    # Define custom values of drag components if needed
    a_custom = None # None or float value if to include
    b_custom = None # None or float value if to include

    main(object, (a_custom, b_custom))
