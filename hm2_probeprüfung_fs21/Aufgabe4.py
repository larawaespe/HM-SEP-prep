import numpy as np
import sympy as sp

x = sp.symbols('x')
f = sp.sin(x)
sp.pprint(sp.integrate(f, (x)))
print(sp.integrate(f, (x, 0, sp.pi)))

# b)


def f2(x):
    return np.sin(x)


def TF(a, b, f):  # a unten b oben
    result = ((f(a) + f(b))/2)*(b-a)
    print("(f(a) + f(b))/2)*(b-a)")
    print("Resulat:", np.round(result, 3))


a = 0
b = np.pi
TF(a, b, f2)

x, h = sp.symbols('x,h', real=True)


def max(f, b, a):
    number_of_step = 1000  # Eventuell anpassen
    step_size = (b-a) / number_of_step
    interval = np.arange(a, b + step_size, step_size)
    fSecondDeviation = sp.diff(f, x, 2)
    print("Ableitung: 2 Grades", fSecondDeviation)
    fSecondDeviationFuction = sp.lambdify(x, fSecondDeviation, "numpy")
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


tol = 10**(-3)
b = np.pi  # oben
f = sp.sin(x)
schritteTrapetz(f, b, a, tol)

# d)


def fT(x):
    return np.sin(x)


def summierteTrapezregel(f, a, b, h):
    n = int(np.ceil((b-a)/h))
    print(n)
    res = (f(a) + f(b))/2.
    for i in range(1, n):
        xi = a + i*h
        res += f(xi)
    return h * res


result = summierteTrapezregel(fT, a, b, 0.0618038723237104)
print("Resultat: ", result)
print("Fehler: ", abs(result - sp.integrate(f, (x, 0, sp.pi))))
