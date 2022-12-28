import numpy as np
import matplotlib.pyplot as plt

min = 0.5  # Ersetzen
max = 1.5  # Ersetzen
abweichung = 10**(-7)  # Ersetzen
x0 = 0.5  # Ersetzen


def f(x):
    return np.log(np.sqrt(x) + 2)  # Ersetzen


def fDev(x):
    return 1 / (2*x + 4 * np.sqrt(x))  # Ersetzen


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


# Apirori
# Graph für Abschätzung wo die Steigung am Grössten ist für die Lipschitz Konstante
x = np.linspace(min, max, 501)
plt.plot(x, fDev(x))
plt.xlabel("x-Label")
plt.ylabel("y-Label")
plt.grid()
plt.show()

x0 = 0.5
x1 = f(x0)
print("iteration 1: ", x0)
print("iteration 2: ", x1)
# Bestimmung der Lipschitz Konstante, Wert einsetzen an dem die Steigung am Grössten ist
a = fDev(min)
print("Lipschitz Konstante a : ", a)
result = np.log((np.abs(abweichung)*(1-a) / np.abs(x1 - x0))) / \
    np.log(a)  # A Priori Abschätzung
print("Anzahl Interationen: ", result)

fixPunktIteration(0.5, 0.0001)  # Ersetzen
