import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


x = np.array([25, 35, 45, 55, 65], dtype=np.float64)
y = np.array([47, 114, 223, 81, 20], dtype=np.float64)

# Startvektor
lam0 = np.array([10**8, 50, 600], dtype=np.float64)  # Aufgabe 1
lam0 = np.array([10**7, 35, 350], dtype=np.float64)
p = sp.symbols('p:{n:d}'.format(n=lam0.size))


def f(x, p):  # Function to edit
    return (p[0] / ((x**2 - p[1]**2)**2 + p[2]**2))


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


# Edit Params
tol = 1e-3
max_iter = 30

##[lam_with, n] = gauss_newton(g, Dg, lam0, tol, max_iter)

[lam_with_d, n_d] = gauss_newton_d(g, Dg, lam0, tol, max_iter, 4, 1)

t = sp.symbols('t')
#F = f(t, lam_with)
#F = sp.lambdify([t], F, 'numpy')
F_d = f(t, lam_with_d)
F_d = sp.lambdify([t], F_d, 'numpy')
t = np.linspace(x.min(), x.max())

plt.plot(x, y, 'o')
#plt.plot(t, F(t), label='Gauss Newton')
plt.plot(t, F_d(t), '--', label='Gauss Newton mit Dämpfung')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title("Ungedämpftes Gaus Newton ")
plt.show()
