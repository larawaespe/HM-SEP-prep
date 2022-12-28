import matplotlib.pyplot as plt
import sympy as sy
import numpy as np

min = 0.5  # Ersetzten
max = 1.5  # Ersetzten
abweichung = 10**(-7)  # Ersetzten
iterations = 10  # Ersetzten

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


x0 = 0.5  # Ersetzen
x1 = f(x0)
a = fd(0.5)  # wert einsetzten mit der gröstmöglichen Steigung
print("iteration 1: ", x0)
print("iteration 2: ", x1)


result = np.log((np.abs(abweichung)*(1-a) / np.abs(x1 - x0))) / \
    np.log(a)  # A Priori Abschätzung
print("Anzahl Interationen: ", result)

apriori = (iterations/(1-a)) * np.abs(x1 - x0)
print("A Priori: ", apriori)
