import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


p = sp.symbols('p0 p1 p2')

x = np.array([0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
y = np.array([39.55, 46.55, 50.13, 51.75, 55.25, 56.79,
             56.78, 59.13, 57.76, 59.39, 60.08])

plt.plot(x, y, 'o')
plt.title("Datenpunkte")
plt.grid()
plt.show()
#(A, Q, r) = (40, 60, 0.4)


def f(x, p):
    return (p[0] + (p[1] - p[0]) * (1 - sp.exp(-x / p[2])))


lam0 = np.array([40, 60, 0.4], dtype=np.float64)
g = sp.Matrix([y[k]-f(x[k], p) for k in range(len(x))])

Dg = g.jacobian(p)

g = sp.lambdify([p], g, 'numpy')
Dg = sp.lambdify([p], Dg, 'numpy')


def gauss_newton_d(g, Dg, lam0, tol, pmax, damping):
    k = 0
    lam = np.copy(lam0)
    increment = tol+1
    err_func = np.linalg.norm(g(lam))**2

    while np.linalg.norm(increment) > tol:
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


tol = 1e-7
#max_iter = 30
pmax = 5
damping = 1
[lam_with, n] = gauss_newton_d(g, Dg, lam0, tol, pmax, damping)
print("A: ", lam_with[0])
print("Q: ", lam_with[1])
print("r: ", lam_with[2])

t = sp.symbols('t')
F = f(t, lam_with)
F = sp.lambdify([t], F, 'numpy')
t = np.arange(0, 3.001, 0.001)

plt.plot(x, y, 'o')
plt.plot(t, F(t))
plt.xlabel('x')
plt.ylabel('y')
plt.title("Gedämpftes Gaus Newton")
plt.show()
