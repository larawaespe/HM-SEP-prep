import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

g = 9.81
vrel = 2600
ma = 300000
me = 80000
te = 190
h = 0.1
a = 0
b = te
mueh = (ma - me) / te
n = int((b-a)/h)
rows = 2  # Anzahl Anfangsbedinungen
x = np.zeros(n+1)
z = np.zeros([rows, n+1])
# Anfangsbedingugnen Anpassen / tiefere Ableitung links
z[:, 0] = np.array([0.0, 0.0])


def f(t, z):
    # Muss von Hand vorbereitet werden
    return np.array([z[1], vrel * mueh / (ma - mueh * t) - g - (np.exp(-z[0] / 8000) / (ma - mueh * t) * z[1]**2)])


def rungeKutta(f, a, b, n, y0):
    x = np.linspace(a, b, n + 1)
    y = np.zeros((np.shape(y0)[0], n+1))
    y[:, 0] = y0

    for i in range(n):
        k1 = f(x[i], y[:, i])
        k2 = f(x[i] + (h/2), y[:, i] + (h/2*k1))
        k3 = f(x[i] + (h/2), y[:, i] + (h/2*k2))
        k4 = f(x[i] + h, y[:, i] + (h*k3))
        y[:, i + 1] = y[:, i] + (h*1/6*(k1+2*k2+2*k3+k4))
    return [x, y]


[x, y] = rungeKutta(f, a, b, n, z[:, 0])

print("Lösung: ",  y[:, :])

plt.plot(x, y[0, :])
plt.title("h")
plt.grid()
plt.legend()
plt.show()
plt.plot(x, y[1, :])
plt.title("h'")
plt.grid()
plt.legend()
plt.show()
plt.plot(x, f(x, z[:, :])[1, :])
plt.title("h''")
plt.grid()
plt.legend()
plt.show()


def modifiziert(f, a, b, n, y0, h):
    xm = np.zeros(n+1)
    xm[0] = a
    ym = np.zeros((np.shape(y0)[0], n+1))
    ym[:, 0] = y0
    for i in range(0, n):
        y_euler = ym[:, i] + h * f(xm[i], ym[:, i])
        k1 = f(xm[i], ym[:, i])
        k2 = f(xm[i] + h, y_euler)
        xm[i + 1] = xm[i] + h
        ym[:, i + 1] = ym[:, i] + h/2 * (k1 + k2)
    return [xm, ym]


[xm, ym] = modifiziert(f, a, b, n, z[:, 0], h)

plt.semilogy(x, np.abs(ym[0, :] - y[0, :]), label="h")
plt.semilogy(x, ym[1, :] - y[1, :], "--", label="h'")
plt.title("relativer Fehler")
plt.grid()
plt.legend()
plt.show()
