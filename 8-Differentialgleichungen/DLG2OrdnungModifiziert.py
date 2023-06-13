import numpy as np
from matplotlib import pyplot as plt

verbose = True
verboseprint = print if verbose else lambda *a, **k: None

a = 0.
b = 1.
h = 0.1
n = np.int((b-a)/h)
rows = 4

z = np.zeros([rows, n+1])


z[:, 0] = np.array([0., 2., 0., 0.])


def f(x, z): return np.array(
    [z[1], z[2], z[3], np.sin(x)+5-1.1*z[3]+0.1*z[2]+0.3*z[0]])


def modifiziert(f, a, b, n, y0, h):
    x = np.zeros(n+1)
    x[0] = a
    y = np.zeros((np.shape(y0)[0], n+1))
    y[:, 0] = y0
    for i in range(0, n):
        y_euler = y[:, i] + h * f(x[i], y[:, i])
        k1 = f(x[i], y[:, i])
        k2 = f(x[i] + h, y_euler)
        x[i + 1] = x[i] + h
        y[:, i + 1] = y[:, i] + h/2 * (k1 + k2)
    return [x, y]


[x, y] = modifiziert(f, a, b, n, z[:, 0], h)
print("Lösung: ", y[0, :])


plt.plot(x, y[0, :], x, y[1, :],
         x, y[2, :], x, y[3, :])
plt.legend(
    ["Lösung y(x)", "y'(x)", "y''(x)", "y'''(x)"])
plt.grid()
plt.show()
