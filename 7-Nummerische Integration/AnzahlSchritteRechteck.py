import numpy as np
import sympy as sp

x, h = sp.symbols('x,h', real=True)
f = sp.ln(x**2)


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


def schritteReckeck(f, b, a, tol):
    maxValue = max(f, b, a)
    hSize = abs(sp.solvers.solve((((h**2)*(b-a)*maxValue)/24) - tol, h)[0])
    print("Gleichung = ", tol, " = ", "h**2/24 * ", maxValue)
    print("h = ", hSize)
    steps = (b-a)/hSize
    print("n = (b-a) / h ")
    print("n (auf ganze Schritte Runden) = ", steps)


tol = 10**(-5)
b = 2  # oben
a = 1  # unten
schritteReckeck(f, b, a, tol)
