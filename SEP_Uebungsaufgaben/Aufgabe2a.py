import numpy as np
import sympy as sp

verbose = True
verboseprint = print if verbose else lambda *a, **k: None

x, y = sp.symbols('x,y')


def Newton(Df, g, numberOfIterations):
    x = np.array([[2], [-1]])

    print("x0: \n", x)
    for i in range(numberOfIterations):
        verboseprint("f:\n", g(x))
        verboseprint("Df:\n", Df(x))
        verboseprint("||f(x)**k||2\n", np.linalg.norm(g(x), 2))
        delta = np.linalg.solve(Df(x), -g(x))
        verboseprint("delta\n", delta)
        xPrev = np.copy(x)
        x = x + delta
        verboseprint("||x**k-x**(k-1)||2\n", np.linalg.norm(x - xPrev, 2))
        print("x", i+1, ":\n", x)


f1 = (1-x**2) - y**2
f2 = (((x-2)**2 / 2) + (y-1)**2 / 4) - 1

f = sp.Matrix([f1, f2])
X = sp.Matrix([x, y])
Df = f.jacobian(X)
print("Jacobian Matrix: \n", Df)

Df0 = Df.subs([(x, 2), (y, -1)])
g = sp.lambdify([([x], [y])], f, 'numpy')
Df = sp.lambdify([([x], [y])], Df, 'numpy')

Newton(Df, g, 2)
