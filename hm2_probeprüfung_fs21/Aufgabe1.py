import numpy as np
import sympy as sp

verbose = True
verboseprint = print if verbose else lambda *a, **k: None

x, y = sp.symbols('x y')

f1 = (x**2 + 1)*(x+y)**2 - 16*x**2
f2 = (y**2 + 1)*(x+y)**2 - 9*y**2
f = sp.Matrix([f1, f2])
X = sp.Matrix([x, y])
Df = f.jacobian(X)


def newton(Dfn, fn, x0, numberOfIterations):
    x = np.copy(x0)
    for i in range(numberOfIterations):
        x = x + np.linalg.solve(Dfn(x), -fn(x))
        verboseprint('Iteration: ', i+1)
        verboseprint('x: \n', x)
        verboseprint('fdelta: ', np.linalg.norm(x-x0, 2))
        verboseprint()
        x0 = np.copy(x)
    return x


fn = sp.lambdify([[[x], [y]]], f, "numpy")
Dfn = sp.lambdify([[[x], [y]]], Df, "numpy")

#Df0 = Df.subs([(x1, 1.1)], [(x2, 0.9)])

# Startvektor
x0 = np.array([[1], [1]])

print("Newtonverfahren: \n", newton(Dfn, fn, x0, 2))
