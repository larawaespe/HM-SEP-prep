import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize
import sympy as sp

x = np.array([2., 2.5, 3., 3.5, 4., 4.5, 5., 5.5, 6., 6.5, 7., 7.5, 8.,
              8.5, 9., 9.5])

y = np.array([159.57209984, 159.8851819, 159.89378952, 160.30305273,
              160.84630757, 160.94703969, 161.56961845, 162.31468058,
              162.32140561, 162.88880047, 163.53234609, 163.85817086,
              163.55339958, 163.86393263, 163.90535931, 163.44385491])


def f(x, p):
    return (p[0] + p[1] * 10 ** (p[2] + (x * p[3]))) / (1 + 10 ** (p[2] + (x * p[3])))


lam0 = np.array([100, 120, 3, -1])
p = sp.symbols('p:{n:d}'.format(n=lam0.size))
g = sp.Matrix([y[k]-f(x[k], p) for k in range(len(x))])
Dg = g.jacobian(p)
g = sp.lambdify([p], g, 'numpy')


def err_func(x):
    return np.linalg.norm(g(x))**2


xopt = scipy.optimize.fmin(err_func, lam0)


t = sp.symbols('t')
F = f(t, xopt)
F = sp.lambdify([t], F, 'numpy')
t = np.linspace(x.min(), x.max())
print(xopt)
plt.plot(x, y, 'o')
plt.plot(t, F(t))
plt.xlabel('x')
plt.ylabel('y')
plt.title("Task c")
plt.show()
