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


y_int = lagrange_int(x, y, 2)
print(y_int)

print("FehlerAbschätzung:")
print("|f(n) - Pn(n)| <= |(x-x0)(x-x1)...(x-xn)| / (n+1)! * max(|f^(n+1)(elipse)|)")
sp.symbols('x')
sp.pprint(sp.diff(f(x), x, 1))

print("Fehler: ")
print("|f(n) - Pn(n)| ", np.abs(f(2) - y_int))
