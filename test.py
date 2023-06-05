import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, np.pi + 0.1, 0.1)
fx = 1/(np.cos(x + np.pi/4)-1)+2
fDev = np.sin(x + np.pi/4)/(np.cos(x + np.pi/4)-1)**2


def F(x):
    return 1/(np.cos(x + np.pi/4)-1)+2


def FDev(x):
    return np.sin(x + np.pi/4)/(np.cos(x + np.pi/4)-1)**2


plt.plot(x, fx, label='f(x)')
plt.plot(x, fDev, label='f\'(x)')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid()
plt.show()


def check_lipschitz_stetig_kontraktiv(Func, Func_deriv, a, b):
    F_x = Func(np.array([a, b]))
    F_min = np.min(F_x)
    F_max = np.max(F_x)
    F_deriv_min = np.abs(Func_deriv(a))
    F_deriv_max = np.abs(Func_deriv(b))
    F_lipschitz_const = max(F_deriv_min, F_deriv_max)

    print(f"\n\n|F_min - F_max| <= F_lipschitz_const * | a - b|")
    print(f"|{F_min}-{F_max}| <= {F_lipschitz_const} * |{a}-{b}|")
    print(f"|{F_min - F_max}| <= {F_lipschitz_const} * |{a - b}|")

    print(f"Lipschitz Constant: {F_lipschitz_const}")

    if abs(F_min - F_max) <= F_lipschitz_const * abs(a - b):
        print("F ist Lipschitz kontraktiv")
        print(f"-> F hat genau einen Fixpunkt approx NS in [{a}, {b}]")
        print(
            f"-> x_n+1 = F(x_n) konvergiert gegen approx. NS für alle Startwerte x_0 in [{a}, {b}]")
    else:
        print(3 * F_lipschitz_const * abs(a - b))
        print("No: NOT Lipschitz stetig bzw. kontraktiv")
        print(f"-> F hat KEINEN Fixpunkt approx NS in [{a}, {b}]")
        print(
            f"-> x_n+1 = F(x_n) konvergiert gegen approx. NS für alle Startwerte x_0 in [{a}, {b}]")
    return F_lipschitz_const


F_lipschitz_const = check_lipschitz_stetig_kontraktiv(
    F, FDev, 1, 2)


def fixpunkt_berechnen_aposteriori(x0, x1, alpha):
    # x0 = Startwert
    # x1 = Approximierter Nullpunkt
    # alpha = Lipschitzkonstante

    aposteriori = alpha / (1 - alpha) * abs(x1 - x0)

    print("\n\nA posteriori:")
    print(f"Errechneter Fehler: {aposteriori}")


fixpunkt_berechnen_aposteriori(1.3376, 1.3441, F_lipschitz_const)


def fixPunktIteration(x0, tol, lambd):
    x1 = 0
    err = 1+tol
    i = 0
    while err > tol:
        print("Iteration : ", i, " Wert: ", x0)
        x1 = F(x0)
        err = lambd/(1-lambd) * np.abs(x1-x0)
        x0 = x1
        i += 1
    print("Iteration : ", i, " Wert: ", x0)


fixPunktIteration(1.3376, 1e-6, F_lipschitz_const)

fx = 1.3477650628673823


def fA(x): return (x-1)/(x-2)-np.cos(x+np.pi/4)
def fB(x): return F(x)
def fC(x): return x+(2-1/(np.cos(x+np.pi/4)-1))
def fD(x): return np.cos(x+np.pi/4)-1/(x-2)-1


print('A:', np.abs(fA(fx)) < 1e-6)
print('B:', np.abs(fB(fx)) < 1e-6)
print('C:', np.abs(fC(fx)) < 1e-6)
print('D:', np.abs(fD(fx)) < 1e-6)
