import numpy as np
import sympy as sp

verbose = True
verboseprint = print if verbose else lambda *a, **k: None


def lagrange_int(x, y, x_int):
    y_int = 0
    endcalc = ""
    for i in range(len(x)):
        p = y[i]
        for j in range(len(x)):
            if i != j:
                p *= (x_int - x[j]) / (x[i] - x[j])
                verboseprint("(" + str(x_int) + " - " +
                             str(x[j]) + ") / (" + str(x[i]) + " - " + str(x[j]) + ") * ")
        y_int += p
        verboseprint("\nL" + str(i) + " = " + str(p / y[i]) + "\n")
        endcalc += str(p / y[i]) + " * " + str(y[i]) + " + "
    verboseprint(endcalc)
    return y_int


x = np.array([-1, 1, 3])
y = np.array([0.5, 2, 8])


def f(x): return 2**x


wert = 2
y_int = lagrange_int(x, y, wert)
print(y_int)

# Fehlerabschätzung
print("\nFehlerAbschätzung:")
print("|f(n) - Pn(n)| <= |(x-x0)(x-x1)...(x-xn)| / (n+1)! * max(|f^(n+1)(elipse)|)")
n = 2  # Anzahl der Stützstellen
k = sp.symbols('k')
s = 2**k  # gleich wie f(x)
ableitung = sp.diff(s, k, n+1)
ableitungNum = sp.lambdify((k), ableitung, 'numpy')
# jenachdem probleme mit minus desshalb np.abs(x), nicht unbedingt nötig
max = np.max(abs(ableitungNum(np.abs(x))))
print("max |f**(n+1)(elipse) = ", max)
print("FehlerAbschätzung: ", np.abs(np.prod(
    (wert - x[:]))) / np.math.factorial(n+1) * max)


print("\nwirklicher Fehler: ")
print("|f(n) - Pn(n)| ", np.abs(f(wert) - y_int))
