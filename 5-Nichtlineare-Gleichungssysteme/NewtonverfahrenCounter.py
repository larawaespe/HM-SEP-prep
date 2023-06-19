import numpy as np
import sympy as sp

verbose = True
verboseprint = print if verbose else lambda *a, **k: None

x1, x2 = sp.symbols('x1 x2')

# Wenn funktion als x = y+x (usw) definiert zuerst = 0 Stellen
f1 = 20 - 18 * x1 - 2 * x2**2
f2 = -4*x2 * (x1 - x2**2)
f = sp.Matrix([f1, f2])
verboseprint("f(x1,x2) = \n", f)
X = sp.Matrix([x1, x2])
Df = f.jacobian(X)
verboseprint("Df(x1,x2) = \n", Df)


def newton(Dfn, fn, x0, numberOfIterations):
    x = np.copy(x0)
    for i in range(numberOfIterations):
        x = x + np.linalg.solve(Dfn(x), -fn(x))
        verboseprint('Iteration: ', i+1)
        verboseprint('x: \n', x)
        verboseprint('f(x): \n', fn(x))
        verboseprint('Df(x): \n', Dfn(x))
        verboseprint('fnorm : ', np.linalg.norm(fn(x0)))
        verboseprint('fdelta: ', np.linalg.norm(x-x0))
        verboseprint()
        x0 = np.copy(x)
    return x


fn = sp.lambdify([[[x1], [x2]]], f, "numpy")
Dfn = sp.lambdify([[[x1], [x2]]], Df, "numpy")

#Df0 = Df.subs([(x1, 1.1)], [(x2, 0.9)])

# Startvektor
x0 = np.array([[1.1], [0.9]])

print("Newtonverfahren: \n", newton(Dfn, fn, x0, 30))
