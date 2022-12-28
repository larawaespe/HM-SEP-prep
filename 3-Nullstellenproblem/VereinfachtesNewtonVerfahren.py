from sympy import *
import numpy as np

# Deviate Ableitung
tol = 1e-7
x0 = 0.5
x = Symbol('x')
y = np.e**(x**2) + x**(-3) - 10  # Ersetzten
yDeviate = y.diff(x)
print("Abgeleitete Funktion: ", yDeviate)
f = lambdify(x, y, 'numpy')
fx0 = lambdify(x, yDeviate, 'numpy')
fDev = fx0(x0)
x = x0
print("Wert der Ableitung: ", fx0)
i = 0
err = 1+tol


# Newton-vereinfacht
# while err > tol:
while i < 10:
    x1 = x0 - f(x0)/fDev
    err = np.abs(x1-x0)
    x0 = x1
    print("Iterationen: ", i, "Wert ", x0)
    i += 1
