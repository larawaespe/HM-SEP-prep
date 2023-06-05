import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

v = sp.Symbol("v")
f = 10 / (-v * sp.sqrt(v))
absoluteValue = sp.integrate(f, (v, 20, 5)).evalf()
print("Integierte Wert: ", absoluteValue)


def f(x):
    return 10 / (-x * np.sqrt(x))


def summierteSimpsonregel(f, a, b, n):
    h = (b-a)/n
    res = (f(a) + f(b))/2.
    for i in range(1, n+1):
        xi = a + i*h
        xin = xi - h
        res += f(xi) + 2. * f((xi + xin)/2.)
    res = res - f(xi)
    return h/3. * res

a = 20
b = 5
n = 5
#n = (b-a)/h

print("|I - Sf(h)| = ", np.abs(absoluteValue - summierteSimpsonregel(f, a, b, n)))
print("Simpson Sf(h) = ", summierteSimpsonregel(f, a, b, n))
