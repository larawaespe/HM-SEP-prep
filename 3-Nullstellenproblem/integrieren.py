from scipy.integrate import quad
from sympy import *

x = Symbol('x')

yInt = integrate(x**2 + 2, x)

print(yInt)

fInt = lambdify(x, yInt, 'numpy')

print(fInt(1))
print(fInt(0))

# Integieren


def integrand(x):
    return x**2 + 2


I = quad(integrand, 0, 1)
# Lösung des Integrals und Fehler
print(I)
