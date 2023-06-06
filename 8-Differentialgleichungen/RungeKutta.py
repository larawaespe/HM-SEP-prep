import numpy as np
import matplotlib.pyplot as plt

verbose = False
verboseprint = print if verbose else lambda *a, **k: None


def rungeKutta(f, a, b, n, y0):
    h = (b-a)/n
    t = np.zeros(n+1)
    y = np.zeros(n+1)

    t[0] = a
    y[0] = y0

    for i in range(0, n):
        verboseprint("y", i, ":", y[i])
        verboseprint("t", i, ":", t[i])
        k1 = f(t[i], y[i])
        k2 = f(t[i] + h/2, y[i] + h/2 * k1)
        k3 = f(t[i] + h/2, y[i] + h/2 * k2)
        k4 = f(t[i] + h, y[i] + h * k3)
        t[i + 1] = t[i] + h
        y[i + 1] = y[i] + \
            h * 1/6 * (k1 + 2*k2 + 2*k3 + k4)
        verboseprint("k1:", k1)
        verboseprint("k2:", k2)
        verboseprint("k3:", k3)
        verboseprint("k4:", k4)
        verboseprint()
    verboseprint("y", i+1, ":", y[i+1])
    verboseprint("t", i+1, ":", t[i+1])
    return t, y


def f_example(x, y):
    return x**2 + 0.1 * y


a = -1.5
b = 1.5
n = 5
y0 = 0

x, y = rungeKutta(
    f_example, a, b, n, y0)

print("x: ", x)
print("y: ", y)

plt.plot(x, y, label="runge Kutta")
plt.legend()
plt.grid()
plt.show()
