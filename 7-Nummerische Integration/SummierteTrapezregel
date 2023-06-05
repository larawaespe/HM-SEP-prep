import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

v = sp.Symbol("v")
f = 10 / (-v * sp.sqrt(v))
absoluteValue = sp.integrate(f, (v, 20, 5)).evalf()
print("Integierte Wert: ", absoluteValue)


def f(x):
    return 10 / (-x * np.sqrt(x))


def summierteTrapezregel(f, a, b, n):
    h = (b-a)/n
    res = (f(a) + f(b))/2.
    for i in range(1, n):
        xi = a + i*h
        res += f(xi)
    return h * res


a = 20
b = 5
n = 5
#n = (b-a)/h

print("|I - Tf(h)| = ", np.abs(absoluteValue - summierteTrapezregel(f, a, b, n)))
print("Trapez Tf(h) = ", summierteTrapezregel(f, a, b, n))
