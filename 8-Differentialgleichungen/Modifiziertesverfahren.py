import numpy as np


def modifiziert(f, a, b, n, y0):
    h = (b-a)/n
    t_modifiziert = np.zeros(n+1)
    y_modifiziert = np.zeros(n+1)

    t_modifiziert[0] = a
    y_modifiziert[0] = y0

    for i in range(0, n):
        y_modifiziert_euler = y_modifiziert[i] + \
            h * f(t_modifiziert[i], y_modifiziert[i])
        k1 = f(t_modifiziert[i], y_modifiziert[i])
        k2 = f(t_modifiziert[i] + h, y_modifiziert_euler)
        t_modifiziert[i + 1] = t_modifiziert[i] + h
        y_modifiziert[i + 1] = y_modifiziert[i] + h/2 * (k1 + k2)
    return t_modifiziert, y_modifiziert


def f_example(x, y):
    return x**2 / y


x, y_modifiziert, = modifiziert(
    f_example, 0, 1.4, 2, 2)
print("x: ", x)
print("y_modifiziert: ", y_modifiziert)
