import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

a, b = sp.symbols(' a b ')
x = np.array([0, 1, 2, 3, 4], dtype=np.float64)
y = np.array([3, 1, 0.5, 0.2, 0.05], dtype=np.float64)


def fNormal(x):
    return a * sp.exp(b*x)  # Anpassen


def fPartialA(x):
    return sp.exp(b*x)  # Anpassen


def fPartialB(x):
    return a * sp.exp(b*x) * x  # Anpassen


f1 = 0
# (y[i] - normalFunction) * partialAFunction --> Anpassen
for i in range(0, x.size):
    f1 = f1+(y[i]-fNormal(x[i])) * fPartialA(x[i])
f1 = -2 * f1
f2 = 0
for i in range(0, x.size):  # Achtung : die Unbekannten sind a und b ( nicht x ) --> Anpassen
    f2 = f2+(y[i]-fNormal(x[i])) * fPartialB(x[i])
f2 = -2 * f2
f = sp.Matrix([f1, f2])
print(f)
lam = sp.Matrix([a, b])
Df = f.jacobian(lam)
f = sp.lambdify([[[a], [b]]], f, "numpy")

Df = sp.lambdify([[[a], [b]]], Df, "numpy")


def newton(f, Df, x0, tol):  # Newtons Methode für Systeme
    n = 0
    x = np.copy(x0)
    err = np.linalg.norm(f(x), 2)
    while err > tol:
        delta = np.linalg.solve(Df(x), -f(x))
        x = x+delta
        err = np.linalg.norm(f(x), 2)
        n = n+1
    return (x, n)


# Aufruf
tol = 1e-5
x0 = np.array([[3, -1]]).T
[xn, n] = newton(f, Df, x0, tol)
print('x_' + str(n) + ' = ' + str(np.reshape(xn, (2))))
