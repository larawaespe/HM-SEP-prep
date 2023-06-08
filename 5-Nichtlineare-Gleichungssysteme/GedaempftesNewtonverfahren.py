import numpy as np
import sympy as sp

x1, x2, x3 = sp.symbols('x1 x2 x3')
kmax = 4


def gedaempftesNwetonVerfahren(Df, f, x0, toleranz):
    x = x0
    tol = 1 + toleranz
    while tol > toleranz:
        k = minK(f, x, Df)
        delta = np.linalg.solve(Df(x), -f(x))
        x = x + (delta / 2 ** k)
        tol = np.linalg.norm(f(x))
    print('\nLösung: \n', x)


def minK(f, x, Df):
    k = 0
    delta = np.linalg.solve(Df(x), -f(x))
    while (np.linalg.norm(f(x + delta / 2**k)) >= np.linalg.norm(f(x))) and k < kmax:
        k += 1
    if ((np.linalg.norm(f(x + delta / 2**k)) >= np.linalg.norm(f(x))) and k == kmax):
        k = 0
    return k


f1 = x1 + x2**2 - x3**2 - 13
f2 = sp.log(x2/4) + sp.exp(0.5 * x3 - 1) - 1
f3 = (x2 - 3)**2 - x3**3 + 7

f = sp.Matrix([f1, f2, f3])
X = sp.Matrix([x1, x2, x3])
x0 = np.array([[1.5], [3], [2.5]], dtype=np.float64)

Df = f.jacobian(X)
print('Df: ')
sp.pprint(Df)

f = sp.lambdify([([x1], [x2], [x3])], f, 'numpy')
Df = sp.lambdify([([x1], [x2], [x3])], Df, 'numpy')

gedaempftesNwetonVerfahren(Df, f, x0, 1e-7)
