import numpy as np


def euler(f, a, b, n, y0):
    # euler verfahren
    h = (b-a)/n

    t_euler = np.zeros(n+1)
    y_euler = np.zeros(n+1)

    t_euler[0] = a
    y_euler[0] = y0

    for i in range(0, n):
        t_euler[i + 1] = t_euler[i] + h
        y_euler[i + 1] = y_euler[i] + h * f(t_euler[i], y_euler[i])
    return t_euler, y_euler


def f_example(x, y):
    return x**2 / y


x, y_euler, = euler(
    f_example, 0, 1.4, 2, 2)
print("x: ", x)
print("y_euler: ", y_euler)
