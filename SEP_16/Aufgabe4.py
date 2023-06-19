import numpy as np

verbose = True
verboseprint = print if verbose else lambda *a, **k: None


def lagrange_int(x, y, x_int):
    y_int = 0
    endcalc = ""
    for i in range(len(x)):
        p = y[i]
        for j in range(len(x)):
            if i != j:
                if (x[j] < 0):
                    num = np.abs(x[j])
                    p *= (x_int + num) / (x[i] + num)
                    verboseprint("(" + str(x_int) + " + " +
                                 str(num) + ") / (" + str(x[i]) + " + " + str(num) + ") * ")
                else:
                    p *= (x_int - x[j]) / (x[i] - x[j])
                    verboseprint("(" + str(x_int) + " - " +
                                 str(x[j]) + ") / (" + str(x[i]) + " - " + str(x[j]) + ") * ")
        y_int += p
        verboseprint("\nL" + str(i) + " = " + str(p / y[i]) + "\n")
        endcalc += str(p / y[i]) + " * " + str(y[i]) + " + "
    verboseprint(endcalc)
    return y_int


x = np.array([(-1.), 0., 2., 3.])
y = np.array([(-2.), 0., 4., 0.])

y_int = lagrange_int(x, y, 1.)
print("Lösung: ")
print(y_int)
