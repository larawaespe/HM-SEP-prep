import numpy as np
import matplotlib.pyplot as plt


def rungeKuttaSchrittweite(f, a, b, h, y0):
    n = int((b-a)/h)
    t = np.zeros(n+1)
    y = np.zeros(n+1)

    t[0] = a
    y[0] = y0

    for i in range(0, n):
        k1 = f(t[i], y[i])
        k2 = f(t[i] + h/2, y[i] + h/2 * k1)
        k3 = f(t[i] + h/2, y[i] + h/2 * k2)
        k4 = f(t[i] + h, y[i] + h * k3)
        t[i + 1] = t[i] + h
        y[i + 1] = y[i] + \
            h * 1/6 * (k1 + 2*k2 + 2*k3 + k4)
    return t, y


def f_example(x, y):
    return x**2 + 0.1 * y


a = -1.5
b = 1.5
h = 0.1
y0 = 0
x, y = rungeKuttaSchrittweite(
    f_example, a, b, h, y0)

print("x: ", x)
print("y: ", y)

plt.plot(x, y, label="runge Kutta")
plt.legend()
plt.grid()
plt.show()
