import numpy as np
import matplotlib.pyplot as plt


def f(x): return x/np.log(x)


def fDev(x): return (np.log(x)-1)/((np.log(x))**2)


def Konditionszah(x):
    return (np.abs(fDev(x)) * np.abs(x)) / np.abs(f(x))


print(Konditionszah(3))

print(Konditionszah(3) * 0.1/3)

x = np.arange(0.1, 10, 0.1)
y = Konditionszah(x)

plt.title('halblogrithmische Darstellung der Konditionszahl')
plt.semilogy(x, y)
plt.xlabel('x')
plt.ylabel('K(x)')
plt.grid()
plt.show()


def isBanachscherfixpunktAndGet():
    min = 0.1
    max = 10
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


print("b: ", isBanachscherfixpunktAndGet())
