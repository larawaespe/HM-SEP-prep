import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

v = sp.Symbol("v")
f = 10 / (-v * sp.sqrt(v))
absoluteValue = sp.integrate(f, (v, 20, 5)).evalf()
print("Integierte Wert: ", absoluteValue)


def f(x):
    return 10 / (-x * np.sqrt(x))


def summierteRechtecksregel(f, a, b, n):
    h = (b-a)/n
    res = 0
    for i in range(0, n):
        xi = a + i*h
        res += f(xi + h / 2.)
    return h * res

a = 20
b = 5
n = 5
#n = (b-a)/h

print("|I - Rf(h)| = ", absoluteValue - summierteRechtecksregel(f, a, b, n))
print("Rechteck Rf(h) = ", summierteRechtecksregel(f, a, b, n))
