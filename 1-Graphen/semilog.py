import numpy as np
import matplotlib.pyplot as plt


x = np.arange(0.1, 101.0, 1.0)


def f(x):
    return 5 / ((2*x**2)**(1/3))


def g(x):
    return 10**5 * (2 * np.e) ** (-x/100)


def h(x):
    return ((10**(2*x))/(2**(5*x)))**2


# beide Achsen werden logarithmisiert für Gerade, wenn funktion: f(x) c*x**a
plt.loglog(x, f(x), label="f(x)")
# y-Achse logarithmisiert für Gerade, wenn funktion: f(x) c*a**x
plt.semilogy(x, g(x), label="g(x)")
plt.semilogy(x, h(x), label="h(x)")
plt.xlabel('x')
plt.ylabel('K(x)')
plt.legend()
plt.grid()
plt.show()
