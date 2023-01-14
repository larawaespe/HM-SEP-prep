import numpy as np
import sympy as sy

x = sy.Symbol('x')
y = sy.exp(x) - (sy.sqrt(x)+2)  # Ersetzten Achtung sympy functions verwenden
yDeviate = y.diff(x)
print("Funktion: ", y)
print("Abgeleitete Funktion: ", yDeviate)

# Für wiederverwendung der Funktion
fDev = sy.lambdify(x, yDeviate, 'numpy')
f = sy.lambdify(x, y, 'numpy')
