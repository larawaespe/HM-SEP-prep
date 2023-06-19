import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x = np.array([500.0, 1000.0, 1500.0, 2500.0, 3500.0,
             4000.0, 4500.0, 5000.0, 5250.0, 5500.0])
y = np.array([10.5, 49.2, 72.1, 85.4, 113.0,
              121.0, 112.0, 80.2, 61.1, 13.8])

plt.plot(x, y, 'o')
plt.grid()
plt.show()


def f1(x): return x**4
def f2(x): return x**3
def f3(x): return x**2
def f4(x): return x
def f5(x): return np.ones_like(x)


A = np.array([f1(x), f2(x), f3(x), f4(x), f5(x)]).T

[Q, R] = np.linalg.qr(A)
lamdaQR = np.linalg.solve(R, Q.T @ y)

print("lamda = ", lamdaQR)


def f(x): return lamdaQR[0] * x**4 + lamdaQR[1] * x**3 + lamdaQR[2] * \
    x**2 + lamdaQR[3] * x + lamdaQR[4]


print("F(x) = ", f(x))

plt.title("Aufgabe 1a")
plt.plot(x, y, 'o', label="Stützstellen")
xarange = np.arange(500., 5501., 1.)
plt.plot(xarange, f(xarange), label="Normalgleichung")
plt.legend()
plt.show()

print(np.max(f(xarange)))
condR = np.linalg.norm(R, np.inf) * np.linalg.norm(np.linalg.inv(R), np.inf)
print("cond(R) = ", condR)


def E(x): return np.linalg.norm(y - f(x))**2


print("Fehlerfunktional: ", E(x))


i = np.where(f(xarange) == max(f(xarange)))
print("max: ", xarange[i])

x = sp.Symbol('x')
f = lamdaQR[0] * x**4 + lamdaQR[1] * x**3 + lamdaQR[2] * \
    x**2 + lamdaQR[3] * x + lamdaQR[4]
fdiff = sp.diff(f, x)
print(fdiff)


f = sp.lambdify(x, f, "numpy")
fdiff = sp.lambdify(x, fdiff, "numpy")

xarange = np.arange(500., 5501., 1.)

tol = 1e-3
err = 1 + tol
x0 = 4122
i = 0

while err > tol:
    # while i < 10:
    x1 = x0 - f(x0)/fdiff(x0)
    err = np.abs(x1-x0)
    x0 = x1
    print("Iterationen: ", i, "Wert ", x0)
    i += 1

print("Nullstelle: ", x0)
plt.title("Aufgabe 1b")
#plt.plot(xarange, f(xarange), label="Funktion")
plt.plot(xarange, fdiff(xarange), label="Ableitung")
plt.legend()
plt.show()
