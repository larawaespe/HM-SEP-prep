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


C = np.array([0.25,  0.25,  0.5,  0.75])  # Spalte
A = np.array([[0.,   0.,     0.],  # Matrix
              [0.5, 0.,    0.],
              [0.5,  0.75,    0.],
              [0.5,  0.75,  1.0]])
B = np.array([1./10., 4./10., 4./10., 1./10.])  # Gewichtung


def customRungeKutta(f, a, b, n, y0):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = np.zeros(n+1)
    y[0] = y0
    for i in range(n):
        k1 = f(x[i] + C[0], y[i])
        k2 = f(x[i] + C[1]*h, y[i] + h*(A[1, 0]*k1))
        k3 = f(x[i] + C[2]*h, y[i] + h*(A[2, 0]*k1 + A[2, 1]*k2))
        k4 = f(x[i] + C[3]*h, y[i] + h*(A[3, 0]*k1 + A[3, 1]*k2 + A[3, 2]*k3))
        y[i+1] = y[i] + h*(B[0]*k1+B[1]*k2+B[2]*k3+B[3]*k4)
    return [x, y]


def f_example(x, y):
    return 1 - y/x


a = 1
b = 6
h = 0.01
n = int((b-a)/h)
y0 = 5

x, y = rungeKutta(
    f_example, a, b, n, y0)

x2, y2 = customRungeKutta(f_example, a, b, n, y0)


def rungeKuttaExakt(x): return x/2 + 9 / (2*x)


print("x: ", x)
print("y: ", y)

plt.plot(x, y, label="runge Kutta")
plt.plot(x, rungeKuttaExakt(x), "--", label="runge Kutta exakt")
plt.plot(x, y2, "-.", label="custom runge Kutta")
plt.legend()
plt.grid()
plt.show()


plt.semilogy(x, np.abs(y - rungeKuttaExakt(x)), label="runge Kutta")
plt.semilogy(x, np.abs(y2 - rungeKuttaExakt(x)), label="custom runge Kutta")
plt.legend()
plt.grid()
plt.show()
