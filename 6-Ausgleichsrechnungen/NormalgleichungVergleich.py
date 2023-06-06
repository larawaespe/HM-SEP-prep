import numpy as np
import matplotlib.pyplot as plt

T = np.array([0.0, 10.0, 20.0, 30.0, 40.0, 50.0,
             60.0, 70.0, 80.0, 90.0, 100.0])
dichte = np.array([999.9, 999.7, 998.2, 995.7, 992.2,
                  988.1, 983.2, 977.8, 971.8, 965.3, 958.4])


def f1(x): return x**2
def f2(x): return x
def f3(x): return np.ones_like(x)


A = np.array([f1(T), f2(T), f3(T)]).T

[Q, R] = np.linalg.qr(A)
lamdaQR = np.linalg.solve(R, Q.T @ dichte)

lambaSolve = np.linalg.solve(A.T @ A, A.T @ dichte)

print("lamdaQR = ", lamdaQR)
print("lambaSolve = ", lambaSolve)


def f(x): return lamdaQR[0] * x**2 + lamdaQR[1] * x + lamdaQR[2]
def d(x): return lambaSolve[0] * x**2 + lambaSolve[1] * x + lambaSolve[2]


print("FQR(T) = ", f(T))
print("F(T) = ", d(T))

plt.title("Aufgabe 1a")
plt.plot(T, dichte, 'o', label="Stützstellen")
plt.plot(T, f(T), label="QR")
plt.plot(T, d(T), label="solve")
plt.legend()

# Aufgabe 1b
condA = np.linalg.norm(A.T @ A, np.inf) * \
    np.linalg.norm(np.linalg.inv(A.T @ A), np.inf)
condR = np.linalg.norm(R, np.inf) * np.linalg.norm(np.linalg.inv(R), np.inf)
print("cond(A) = ", condA)
print("cond(R) = ", condR)

# Aufgabe 1c
# polifit
[a, b, c] = np.polyfit(T, dichte, 2)
print("a", a)
print("b", b)
print("c", c)

plt.plot(T, a * T**2 + b * T + c, label="polyfit")
plt.legend()
plt.show()

# Aufgabe 1c
# Fehlerfunktionale


def EQR(x): return np.linalg.norm(dichte - f(x))**2
def ESolve(x): return np.linalg.norm(dichte - d(x))**2
def Ec(x): return np.linalg.norm(dichte - (a * x**2 + b * x + c))**2


print("Fehlerfunktional QR =", EQR(T))
print("Fehlerfunktional Solve =", ESolve(T))
print("Fehlerfunktional QR =", Ec(T))
