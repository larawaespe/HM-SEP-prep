import numpy as np
import sympy as sp

verbose = False
verboseprint = print if verbose else lambda *a, **k: None

x, y = sp.symbols('x y')
f1 = x**2/186**2 - y**2/(300**2 - 186**2) - 1
f2 = (y-500)**2/279**2 - (x-300)**2/(500**2 - 279**2) - 1

f = sp.Matrix([f1, f2])
X = sp.Matrix([x, y])
Df = f.jacobian(X)


def newton(Dfn, fn, schnittpunkt, precision):
    print('\n Graphisher Schnittpunkt: \n', schnittpunkt)
    x = schnittpunkt
    tol = np.linalg.norm(fn(x))
    counter = 0
    Dfn0 = Dfn(x)
    while tol > precision:
        x = x + np.linalg.solve(Dfn0, -fn(x))
        tol = np.linalg.norm(fn(x))
        counter += 1
        verboseprint("x", counter, "\n", x)
        verboseprint("tol: ", tol)
    return x


fn = sp.lambdify([[[x], [y]]], f, "numpy")
Dfn = sp.lambdify([[[x], [y]]], Df, "numpy")

# Schnittpunkte (graphisch) abgeschätzt
s1 = np.array([[-1280], [1596]], dtype=np.float64)
s2 = np.array([[743], [909]], dtype=np.float64)
s3 = np.array([[252], [205]], dtype=np.float64)
s4 = np.array([[-194], [56]], dtype=np.float64)

toleranz = 1e-5

print("schnittpunkt 1: \n", newton(Dfn, fn, s1, toleranz))
print("schnittpunkt 2: \n", newton(Dfn, fn, s2, toleranz))
print("schnittpunkt 3: \n", newton(Dfn, fn, s3, toleranz))
print("schnittpunkt 4: \n", newton(Dfn, fn, s4, toleranz))
