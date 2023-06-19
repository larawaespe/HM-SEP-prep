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


x = np.array([0, 2500, 5000, 10000])
y = np.array([1013, 747, 540, 226])

y_int = lagrange_int(x, y, 3750)
print("Lösung: ")
print(y_int)
