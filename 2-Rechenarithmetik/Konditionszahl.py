import numpy as np
import matplotlib.pyplot as plt
from sympy import *


def f(x): return x**2 * np.sin(x)
# Ableitung von f(x)
def fDev(x): return x**2*np.cos(x) + 2*x*np.sin(x)


def Konditionszah(x):
    return (np.abs(fDev(x)) * np.abs(x)) / np.abs(f(x))


def showCond():
    x = Symbol('x')
    ff = x**2 * sin(x)
    fDevv = ff.diff(x)
    cond = fDevv*x/ff
    print("Konditionszahl")
    print(simplify(cond))


# Relativer Fehler
# Näherungsweise
# |(f(x)-f(x0))/f(x0)| = K(x0)*|(x-x0)/x0|
#
# Aus |(f(x)-f(x0))/f(x0)| <= 0.1 folgt
#
# |x-x0| <= 0.1/K(x0)*x0
x0 = np.pi / 3
abweichung = 0.1
xExakt = np.abs(f(x0))
absoluterFehler = abweichung / Konditionszah(x0)*x0
print("absoluterFehler ", absoluterFehler)

# Konditionszahl gegen null Konvergieren lassen
print('Konditionszahl', [Konditionszah(10**-n) for n in range(1, 6)])

# Konditionszahl halblogarithmisch ausgeben
x = np.arange(-2*np.pi, 3*np.pi, 10**-4)
y = Konditionszah(x)

plt.title('halblogrithmische Darstellung der Konditionszahl')
plt.semilogy(x, y)
plt.xlabel('x')
plt.ylabel('K(x)')
plt.grid()
plt.show()

# Konditionszahl nicht halblogarithmisch ausgeben
x = np.arange(-5, 5, 0.1)
y = Konditionszah(x)
plt.title('normale Darstellung der Konditionszahl')
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('K(x)')
plt.grid()
plt.show()
