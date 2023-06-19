import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

verbose = False
verboseprint = print if verbose else lambda *a, **k: None

x, y = sp.symbols('x y')
a = 2
b = 4
f1 = 1 - x**2 - y**2
f2 = (x - 2)**2 / a + (y - 1)**2 / b - 1

f = sp.Matrix([f1, f2])
print("f(x,y) = ")
sp.pprint(f)
X = sp.Matrix([x, y])
Df = f.jacobian(X)
print("Df(x,y) = ")
sp.pprint(Df)
# sp.pprint(-Df.inv())
#S = -Df.inv() * f
# sp.pprint(S)
#sp.pprint(S.subs([(x, 2), (y, -1)]))


def newton(Dfn, fn, schnittpunkt, precision):
    x = schnittpunkt
    tol = np.linalg.norm(fn(x))
    counter = 0
    while tol > precision:
        x = x + np.linalg.solve(Dfn(x), -fn(x))
        tol = np.linalg.norm(fn(x))
        counter += 1
        verboseprint("x", counter, "\n", x)
        verboseprint("tol: ", tol)
    return x


fn = sp.lambdify([[[x], [y]]], f, "numpy")
Dfn = sp.lambdify([[[x], [y]]], Df, "numpy")

# Schnittpunkte (graphisch) abgeschätzt
s1 = np.array([[2], [-1]], dtype=np.float64)

toleranz = 1e-8
print("x1: \n", s1 + np.linalg.solve(Dfn(s1), -fn(s1)))
print("schnittpunkt 1: \n", newton(Dfn, fn, s1, toleranz))

#x = np.linspace(0, 100, 100)
#y = np.linspace(0, 100, 100)

# plt.plot()
