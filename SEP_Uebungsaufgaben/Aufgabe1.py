import numpy as np
import sympy as sp

verbose = False
verboseprint = print if verbose else lambda *a, **k: None

a, b, c = sp.symbols('a b c')
f1 = a + b * sp.exp(c * 1.0) - 40
f2 = a + b * sp.exp(c * 1.6) - 250
f3 = a + b * sp.exp(c * 2.0) - 800

f = sp.Matrix([f1, f2, f3])
print("f(a,b,c) = ")
sp.pprint(f)
print()
X = sp.Matrix([a, b, c])
Df = f.jacobian(X)
print("Df(a,b,c) = ")
sp.pprint(Df)


def newton(Dfn, fn, x0, numberOfIterations):
    x = x0
    for i in range(numberOfIterations):
        print("f(1,2,3) =")
        print(fn(x))
        print("Df(1,2,3) =")
        print(Dfn(x))
        x = x + np.linalg.solve(Dfn(x), -fn(x))
    return x


fn = sp.lambdify([[[a], [b], [c]]], f, "numpy")
Dfn = sp.lambdify([[[a], [b], [c]]], Df, "numpy")

x0 = np.array([[1], [2], [3]], dtype=np.float64)

result = newton(Dfn, fn, x0, 1)

print("schnittpunkt 1: \n", result)

# b)

t = sp.symbols('t')
a = result[0]
b = result[1]
c = result[2]

g1 = a + b * sp.exp(c * t)
f1 = g1 - 1600

g = sp.Matrix(f1)
print("g(t) = ")
sp.pprint(g)
print()
Xg = sp.Matrix([t])
Dg = g.jacobian(Xg)
print("Df(t) = ")
sp.pprint(Dg)


def newtontol(Dfn, fn, schnittpunkt, precision):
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


fng = sp.lambdify([[t]], g, "numpy")
Dfng = sp.lambdify([[t]], Dg, "numpy")

x0 = np.array([[2]], dtype=np.float64)


toleranz = 1e-4

print("t: \n", newtontol(Dfng, fng, x0, toleranz))
