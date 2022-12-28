from sympy import *
import numpy as np

# Deviate Ableitung
x = Symbol('x')
y = (230*x**4 + 18*x**3 + 9*x**2 - 9) / 221
yDeviate = y.diff(x)
print("Abgeleitete Funktion: ", yDeviate)
f = lambdify(x, yDeviate, 'numpy')
print("a:", f(0.5))
