import numpy as np
import matplotlib.pyplot as plt

min = -0.5  # Ersetzen
max = 0.5  # Ersetzen
abweichung = 10**(-9)  # Ersetzen
x0 = 0  # Ersetzen


def f(x):
    return (230*x**4+18*x**3+9*x**2-9) / 221  # Ersetzen


def fDev(x):
    return 920*x**3/221 + 54*x**2/221 + 18*x/221  # Ersetzen


def fixPunktIteration(x0, tol):
    x1 = 0
    err = 1+tol
    i = 0
    while err > tol:
        print("Iteration : ", i, " Wert: ", x0)
        x1 = f(x0)
        err = abs(x1-x0)
        x0 = x1
        i += 1


def isBanachscherfixpunktAndGet():
    fx = f(np.array([min, max]))
    F_min = np.min(fx)
    F_max = np.max(fx)
    F_deriv_min = np.abs(fDev(min))
    F_deriv_max = np.abs(fDev(max))
    F_lipschitz_const = np.max(np.array([F_deriv_min, F_deriv_max]))

    print(f"a < 1: {F_lipschitz_const} < 1")
    if F_lipschitz_const < 1:
        print("First Condition is True")
    else:
        print("First Condition is False")
    print(f"f(x) > x: {F_min}>{min} and f(y) < y: {F_max}<{max}")
    if F_min > min and F_max < max:
        print("Second Condition is True")
    else:
        print("Second Condition is False")
    print("if both conditions are true banascher fixpunkt is true")

    return F_lipschitz_const


def aprioriAbschaetzung():
    x1 = f(x0)
    return np.log((np.abs(abweichung))*(1-a) / np.abs(x1 - x0)) / np.log(a)


# Apirori
# Graph für Abschätzung wo die Steigung am Grössten ist für die Lipschitz Konstante
x = np.linspace(min, max, 501)
plt.plot(x, fDev(x))
plt.xlabel("x-Label")
plt.ylabel("y-Label")
plt.grid()
plt.show()

# Bestimmung der Lipschitz Konstante, Wert einsetzen an dem die Steigung am Grössten ist
a = isBanachscherfixpunktAndGet()
print("\nLipschitz Konstante a : ", a)
result = aprioriAbschaetzung()
print("Anzahl Interationen: ", result)

fixPunktIteration(x0, abweichung)  # Ersetzen
