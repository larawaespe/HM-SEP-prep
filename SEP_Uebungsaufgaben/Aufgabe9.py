import numpy as np
from matplotlib import pyplot as plt

a = 0.  # Intervall
b = 3.
h = 0.05  # Schrittgrösse, anpassen
n = int((b-a)/h)
rows = 2  # Anzahl Anfangsbedinungen
x = np.zeros(n+1)
z = np.zeros([rows, n+1])
# Anfangsbedingugnen Anpassen / tiefere Ableitung links
z[:, 0] = np.array([20.0, 0.0])


def f(x, z):
    # Muss von Hand vorbereitet werden
    return np.array([z[1],  -0.1 * z[1] * np.abs(z[1]) - 10])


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

print("Lösung: ",  y[0, :])

plt.plot(x, y[0, :], label="position")
plt.plot(x, y[1, :], label="geschwindigkeit")
plt.grid()
plt.legend()
plt.show()

# b)


def rungeKuttax(f, a, b, n, y0):
    x = np.linspace(a, b, n + 1)
    y = np.zeros((np.shape(y0)[0], n+1))
    y[:, 0] = y0
    for i in range(n):
        if (y[0, i] < 0 and y[1, i] < 0):
            y[1, i] = -y[1, i]

        k1 = f(x[i], y[:, i])
        k2 = f(x[i] + (h/2), y[:, i] + (h/2*k1))
        k3 = f(x[i] + (h/2), y[:, i] + (h/2*k2))
        k4 = f(x[i] + h, y[:, i] + (h*k3))
        y[:, i + 1] = y[:, i] + (h*1/6*(k1+2*k2+2*k3+k4))
    return [x, y]


a = 0
b = 8
h = 0.05
n = int((b-a)/h)
rows = 2  # Anzahl Anfangsbedinungen
x = np.zeros(n+1)
z = np.zeros([rows, n+1])
# Anfangsbedingugnen Anpassen / tiefere Ableitung links
z[:, 0] = np.array([20.0, 0.0])
[x, y] = rungeKuttax(f, a, b, n, z[:, 0])
print("Lösung: ",  y[0, :])

plt.plot(x, y[0, :], label="position")
plt.plot(x, y[1, :], label="geschwindigkeit")
plt.grid()
plt.legend()
plt.show()
