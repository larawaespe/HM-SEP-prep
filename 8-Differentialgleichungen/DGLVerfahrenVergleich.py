import matplotlib.pyplot as plt
import numpy as np


def euler(f, a, b, n, y0):
    h = (b-a)/n
    x = np.linspace(a, b, n+1)
    y = np.zeros(x.shape)
    y[0] = y0
    for i in range(0, n):
        y[i + 1] = y[i] + h * f(x[i], y[i])
    return [x, y]


def mittlepunkt(f, a, b, n, y0):
    h = (b-a)/n
    x = np.linspace(a, b, n+1)
    y = np.zeros(x.shape)
    y[0] = y0
    for i in range(n):
        xh2 = x[i] + (h/2)
        yh2 = y[i] + (h/2*f(x[i], y[i]))
        y[i + 1] = y[i] + h * f(xh2, yh2)
    return [x, y]


def modfifzierterEuler(f, a, b, n, y0):
    h = (b-a)/n
    x = np.linspace(a, b, n+1)
    y = np.zeros(x.shape)
    y[0] = y0
    for i in range(n):
        k1 = f(x[i], y[i])
        yEuler = y[i] + h*k1
        k2 = f(x[i + 1], yEuler)
        y[i + 1] = (y[i] + h * ((k1 + k2) / 2))
    return [x, y]


def rungeKutta(f, a, b, n, y0):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = np.zeros(x.shape)
    y[0] = y0
    for i in range(n):
        k1 = f(x[i], y[i])
        k2 = f(x[i] + (h/2), y[i] + (h/2*k1))
        k3 = f(x[i] + (h/2), y[i] + (h/2*k2))
        k4 = f(x[i] + h, y[i] + (h*k3))
        y[i+1] = y[i] + (h*1/6*(k1+2*k2+2*k3+k4))
    return [x, y]


def f(x, y):
    return x**2/y


def fExact(x):
    return np.sqrt((2 * x ** 3 / 3) + 4)


y0 = 2
a = 0
b = 10
h = 0.1
n = int((b - a) / h)

x_euler, y_euler = euler(f, a, b, n, y0)
x_mittlepunkt, y_mittlepunkt = mittlepunkt(f, a, b, n, y0)
x_ModfifzierterEuler, y_ModfifzierterEuler = modfifzierterEuler(f, a, b, n, y0)
x_rungeKutta, y_rungeKutta = rungeKutta(f, a, b, n, y0)

plt.plot(x_euler, y_euler, label="y_euler")
plt.plot(x_mittlepunkt, y_mittlepunkt, label="y_mittlepunkt")
plt.plot(x_ModfifzierterEuler, y_ModfifzierterEuler,
         label="y_ModfifzierterEuler")
plt.plot(x_rungeKutta, y_rungeKutta, label="y_rungeKutta")
plt.plot(x_rungeKutta, fExact(x_rungeKutta), label="y_exact")
plt.legend()
plt.show()

plt.semilogy(x_euler, np.abs(fExact(x_euler) - y_euler), label="y_euler")
plt.semilogy(x_mittlepunkt, np.abs(fExact(x_mittlepunkt) -
             y_mittlepunkt), label="y_mittlepunkt")
plt.semilogy(x_ModfifzierterEuler, np.abs(fExact(x_ModfifzierterEuler) -
             y_ModfifzierterEuler), label="y_ModfifzierterEuler")
plt.semilogy(x_rungeKutta, np.abs(
    fExact(x_euler) - y_rungeKutta), label="y_rungeKutta")
plt.legend()
plt.show()
