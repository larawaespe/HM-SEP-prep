import matplotlib.pyplot as plt
import sympy as sy
import numpy as np

min = 0.5  # Ersetzten
max = 1.5  # Ersetzten
abweichung = 10**(-7)  # Ersetzten

# Deviate Ableitung
xSymbol = sy.Symbol('x')
y = sy.log(sy.sqrt(xSymbol) + 2)  # Ersetzten
yDeviate = y.diff(xSymbol)
print("Abgeleitete Funktion: ", yDeviate)


def f(x):
    return np.log(np.sqrt(x) + 2)  # Ersetzen


# Ableitungsfunktion, falls nicht geht fDev() deklarieren und abgeleitete Funktion reinkopieren
fDev = fd = sy.lambdify(xSymbol, yDeviate, 'numpy')


# Graph für Abschätzung wo die Steigung am Grössten ist für die Lipschitz Konstante
x = np.linspace(min, max, 501)
plt.plot(x, fDev(x))
plt.xlabel("x-Label")
plt.ylabel("y-Label")
plt.grid()
plt.show()

xPrev = 0.5  # Ersetzen
xn = f(xPrev)
a = fDev(min)  # wert einsetzten mit der gröstmöglichen Steigung
print("iteration 1: ", xPrev)
print("iteration 2: ", xn)


result = a / (1-a) * np.abs(xn - xPrev)  # A Post Priori Abschätzung
print("Post Priori: ", result)
