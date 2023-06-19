import numpy as np
import sympy as sp
t = sp.symbols('t')
a = -5.39332183
b = 2.52363039
c = 2.86818502

g1 = a + b * sp.exp(c * t)
print(g1)

f1 = g1 - 1600

gDef = sp.diff(f1, t)
print(gDef)

gDev = sp.lambdify(t, gDef, 'numpy')
g = sp.lambdify(t, f1, 'numpy')

x0 = np.array([[2]], dtype=np.float64)

toleranz = 1e-4
err = 1 + toleranz
while err > toleranz:
    # while i < 10:
    x1 = x0 - g(x0)/gDev(x0)
    err = np.abs(x1-x0)
    x0 = x1

print("schnittpunkt 2: \n", x0)
