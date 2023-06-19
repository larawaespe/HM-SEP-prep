import numpy as np
from matplotlib import pyplot as plt

a = 0.  # Intervall
b = 20.
h = 0.1  # Schrittgrösse, anpassen
n = int((b-a)/h)
rows = 2  # Anzahl Anfangsbedinungen
x = np.zeros(n+1)
z = np.zeros([rows, n+1])
# Anfangsbedingugnen Anpassen / tiefere Ableitung links
z[:, 0] = np.array([0.0, 100.0])


def f(x, z):
    m = 97000
    # Muss von Hand vorbereitet werden
    return np.array([z[1],  -5/m*z[1]-570000/m])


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

plt.plot(x, y[0, :], label="lösung")
plt.plot(x, y[1, :], label="y'")
plt.grid()
plt.legend()
plt.show()

i = np.where(y[0, :] == max(y[0, :]))
print(i)  # shows where max
print("Bremsweg -->", y[0, i[0][0]])
print("Zeit -->", x[i[0][0]])
print("Geschwindigkeit -->", y[1, i[0][0]])
# Bremsweg --> 810
# Zeit --> 17
