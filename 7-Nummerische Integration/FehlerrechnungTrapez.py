import numpy as np
import sympy as sp

x, h = sp.symbols('x,h', real=True)
f = sp.exp(-x**2)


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
    return steps


tol = 10**(-5)
b = 0.5  # oben
a = 0  # unten
steps = schritteTrapetz(f, b, a, tol)
n = int(np.ceil(steps))
print("n rounded up = ", n)
hnew = (b-a)/n
print("hnew = ", hnew)
ff = sp.lambdify((x), f, 'numpy')

# calculate the integral
res = (ff(a) + ff(b))/2.
for i in range(1, n):
    xi = a + i*hnew
    res += ff(xi)
print("Lösung anhand max Fehler", hnew * res)
