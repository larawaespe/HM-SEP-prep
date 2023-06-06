import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


x = np.array([0.1, 0.3, 0.7, 1.2, 1.6, 2.2, 2.7,
             3.1, 3.5, 3.9], dtype=np.float64)
y = np.array([0.558, 0.569, 0.176, -0.207, -0.133, 0.132,
             0.055, -0.090, -0.069, 0.027], dtype=np.float64)

# Startvektor
lam0 = np.array([1, 2, 2, 1], dtype=np.float64)
p = sp.symbols('p:{n:d}'.format(n=lam0.size))


def f(x, p):  # Function to edit
    return (p[0]*sp.exp(-p[1]*x)*sp.sin(p[2]*x+p[3]))


g = sp.Matrix([y[k]-f(x[k], p) for k in range(len(x))])
Dg = g.jacobian(p)
g = sp.lambdify([p], g, 'numpy')
Dg = sp.lambdify([p], Dg, 'numpy')


def gauss_newton(g, Dg, lam0, tol, max_iter):
    k = 0
    lam = np.copy(lam0)
    increment = tol+1
    err_func = np.linalg.norm(g(lam))**2

    # Hier kommt Ihre Abbruchbedingung, die tol und max_iter berücksichtigen muss#
    while np.linalg.norm(increment) > tol and max_iter > k:

        # QR-Zerlegung von Dg(lam) und delta als Lösung des lin. Gleichungssystems
        [Q, R] = np.linalg.qr(Dg(lam))
        # Achtung: flatten() braucht es, um aus dem Spaltenvektor delta wieder
        delta = np.linalg.solve(R, -Q.T @ g(lam)).flatten()
        # eine "flachen" Vektor zu machen, da g hier nicht mit Spaltenvektoren als Input umgehen kann

        # Update des Vektors Lambda
        lam = lam + delta
        err_func = np.linalg.norm(g(lam))**2
        increment = np.linalg.norm(delta)
        k = k+1
        print('Iteration: ', k)
        print('lambda = ', lam)
        print('Inkrement = ', increment)
        print('Fehlerfunktional =', err_func)
    return (lam, k)


# Edit Params
tol = 1e-5
max_iter = 30

[lam_with, n] = gauss_newton(g, Dg, lam0, tol, max_iter)

t = sp.symbols('t')
F = f(t, lam_with)
F = sp.lambdify([t], F, 'numpy')
t = np.linspace(x.min(), x.max())

plt.plot(x, y, 'o')
plt.plot(t, F(t))
plt.xlabel('x')
plt.ylabel('y')
plt.title("Ungedämpftes Gaus Newton ")
plt.show()
