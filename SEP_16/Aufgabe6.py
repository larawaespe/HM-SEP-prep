import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

p = sp.symbols('p0 p1 p2')
x = np.array([0.0, 14.0, 28.0, 42.0, 56.0])
y = np.array([29.0, 2072.0, 15798.0, 25854.0, 28997.0])

plt.plot(x, y, 'ro')
plt.grid()
plt.show()

print(np.log(2072./29.) / 14)


def f(x, p):
    return (p[0]/((p[0]-p[1])/p[1] * sp.exp(-p[2] * x) + 1))


lam0 = np.array([30000, 200, 0.5], dtype=np.float64)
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
pmax = 10
damping = 1
[lam_with, n] = gauss_newton_d(g, Dg, lam0, tol, max_iter, pmax, damping)

t = sp.symbols('t')
F = f(t, lam_with)
F = sp.lambdify([t], F, 'numpy')
t = np.linspace(-5, 70)

plt.plot(x, y, 'o')
plt.plot(t, F(t))
plt.xlabel('x')
plt.ylabel('y')
plt.title("Gedämpftes Gaus Newton")
plt.show()
