import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

v = sp.Symbol("v")
u = 2000
m0 = 10000
q = 100
g = 9.8
f = u * sp.log(m0 / (m0 - q * v)) - g * v
absoluteValue = sp.integrate(f, (v, 0, 30)).evalf()
print("Integierte Wert: ", absoluteValue)


def f(x):
    return u * np.log(m0 / (m0 - q * x)) - g * x


def summierteTrapezregel(f, a, b, n):
    h = (b-a)/n
    res = (f(a) + f(b))/2.
    print("f(a): ", f(a))
    print("f(b): ", f(b))
    print("res: ", res)
    for i in range(1, n):
        xi = a + i*h
        print("xi: ", xi)
        res += f(xi)
        print("f(xi): ", f(xi))
        print("res: ", res)
        print()
    return h * res


a = 0
b = 30
h = 10
n = int((b-a)/h)
#n = (b-a)/h

print("|I - Tf(h)| = ", np.abs(absoluteValue - summierteTrapezregel(f, a, b, n)))
print("Trapez Tf(h) = ", summierteTrapezregel(f, a, b, n))


x, h = sp.symbols('x,h', real=True)
f = u * sp.log(m0 / (m0 - q * x)) - g * x


def max(f, b, a):
    number_of_step = 1000  # Eventuell anpassen
    step_size = (b-a) / number_of_step
    interval = np.arange(a, b + step_size, step_size)
    fSecondDeviation = sp.diff(sp.diff(f, x), x)
    print("Ableitung: 2 Grades", fSecondDeviation)
    fSecondDeviationFuction = sp.lambdify((x), fSecondDeviation)
    max = np.max(abs(fSecondDeviationFuction(interval)))
    print("Max wert: ", max)
    return max


def schritteTrapetz(f, b, a, tol):
    maxValue = max(f, b, a)
    hSize = abs(sp.solvers.solve((((h**2)*(b-a)*maxValue)/12) - tol, h)[0])
    print("Gleichung = ", tol, " = ", "h**2/12 * ", maxValue)
    print("h = ", hSize)
    steps = (b-a)/hSize
    print("n = (b-a) / h ")
    print("n (auf ganze Schritte Runden) = ", steps)


tol = 10**(-1)
schritteTrapetz(f, b, a, tol)
