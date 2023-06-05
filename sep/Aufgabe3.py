import numpy as np
import matplotlib.pyplot as plt


def f(x): return (np.exp(x) + np.exp(-x))/2-x-2


x = np.arange(-2, 3, 0.1)
y = f(x)
plt.title('Funktion')
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid()
plt.show()


def sekantenVerfahren(x0, x1, tol):
    print(f(x0-tol)*f(x0+tol))
    while f(x0-tol)*f(x0+tol) > 0:
        print("Wert: ", x0)
        temp = x1
        x1 = x1 - ((x1-x0) / (f(x1) - f(x0))) * f(x1)
        x0 = temp
    return x0


print("positive Nullstelle: ", sekantenVerfahren(2, 3, 10**-7))


def fDev(x): return np.exp(x)/2 - 1 - np.exp(-x)/2


def newton(x0, tol):
    while f(x0-tol)*f(x0+tol) > 0:
        # while i < 10:
        x1 = x0 - f(x0)/fDev(x0)
        x0 = x1
        print("Wert ", x0)
    return x0


print("negative Nullstelle: ", newton(-0.5, 10**-7))
