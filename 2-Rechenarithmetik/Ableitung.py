import numpy as np
import sympy as sy

x = sy.Symbol('x')
# Ersetzten Achtung sympy functions verwenden
y = (sy.exp(x) + sy.exp(-x))/2-x-2
yDeviate = y.diff(x)
print("Funktion: ", y)
print("Abgeleitete Funktion: ", yDeviate)

# Für wiederverwendung der Funktion
fDev = sy.lambdify(x, yDeviate, 'numpy')
f = sy.lambdify(x, y, 'numpy')
