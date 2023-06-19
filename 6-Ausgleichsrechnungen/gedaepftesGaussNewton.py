import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

p = sp.symbols('p0 p1 p2 p3')
x = np.array([0.1, 0.3, 0.7, 1.2, 1.6, 2.2, 2.7,
             3.1, 3.5, 3.9], dtype=np.float64)
y = np.array([0.558, 0.569, 0.176, -0.207, -0.133, 0.132,
             0.055, -0.090, -0.069, 0.027], dtype=np.float64)


def f(x, p):
    return (p[0]*sp.exp(-p[1]*x)*sp.sin(p[2]*x+p[3]))


lam0 = np.array([1, 2, 2, 1], dtype=np.float64)
g = sp.Matrix([y[k]-f(x[k], p) for k in range(len(x))])

Dg = g.jacobian(p)

g = sp.lambdify([p], g, 'numpy')
Dg = sp.lambdify([p], Dg, 'numpy')


def gauss_newton_d(g, Dg, lam0, tol, max_iter, pmax, damping):
    k = 0
    lam = np.copy(lam0)
    increment = tol+1
    err_func = np.linalg.norm(g(lam))**2

    while np.linalg.norm(increment) > tol and k < max_iter:
        # QR-Zerlegung von Dg(lam)
        [Q, R] = np.linalg.qr(Dg(lam))
        # Achtung: flatten() braucht es, um aus dem Spaltenvektor delta wieder
        delta = np.linalg.solve(R, -Q.T @ g(lam)).flatten()
        # eine "flachen" Vektor zu machen, da g hier nicht mit Spaltenvektoren als Input umgehen kann
        # hier kommt die Däfmpfung, falls damping = 1
        p = 0
        if damping == 1:
            while np.linalg.norm(g(lam + delta / 2**p)) >= np.linalg.norm(g(lam)) and p < pmax:
                p += 1
            if ((np.linalg.norm(g(lam + delta / 2**p)) >= np.linalg.norm(g(lam))) and p == pmax):
                p = 0

        # Update des Vektors Lambda
        lam = lam + delta / 2**p
        err_func = np.linalg.norm(g(lam))**2
        increment = np.linalg.norm(delta)
        k = k+1
        print('Iteration: ', k)
        print('lambda = ', lam)
        print('Inkrement = ', increment)
        print('Fehlerfunktional =', err_func)
    return (lam, k)


tol = 1e-5
max_iter = 30
pmax = 5
damping = 1
[lam_with, n] = gauss_newton_d(g, Dg, lam0, tol, max_iter, pmax, damping)

t = sp.symbols('t')
F = f(t, lam_with)
F = sp.lambdify([t], F, 'numpy')
t = np.linspace(x.min(), x.max())

plt.plot(x, y, 'o')
plt.plot(t, F(t))
plt.xlabel('x')
plt.ylabel('y')
plt.title("Gedämpftes Gaus Newton")
plt.show()
