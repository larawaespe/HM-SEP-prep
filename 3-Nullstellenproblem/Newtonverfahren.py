from sympy import *
import numpy as np

# Deviate Ableitung
tol = 1e-7
x0 = 2
x = Symbol('x')
# Wenn Schnittpunkt von 2 Funktionen dann f1-f2 für y
y = np.e**(x) - (sqrt(x)+2)  # Ersetzten
yDeviate = y.diff(x)
print("Abgeleitete Funktion: ", yDeviate)
fDev = lambdify(x, yDeviate, 'numpy')
f = lambdify(x, y, 'numpy')
fx0 = fDev(x0)
x = x0
print("Wert der Ableitung: ", fx0)
i = 0
err = 1+tol


# Newton
while err > tol:
    # while i < 10:
    x1 = x0 - f(x0)/fDev(x0)
    err = np.abs(x1-x0)
    x0 = x1
    print("Iterationen: ", i, "Wert ", x0)
    i += 1
