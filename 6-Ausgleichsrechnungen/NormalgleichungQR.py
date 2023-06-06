import numpy as np
import matplotlib.pyplot as plt

x = np.array([0.0, 10.0, 20.0, 30.0, 40.0, 50.0,
             60.0, 70.0, 80.0, 90.0, 100.0])
y = np.array([999.9, 999.7, 998.2, 995.7, 992.2,
              988.1, 983.2, 977.8, 971.8, 965.3, 958.4])


def f1(x): return x**2
def f2(x): return x
def f3(x): return np.ones_like(x)


A = np.array([f1(x), f2(x), f3(x)]).T

[Q, R] = np.linalg.qr(A)
lamdaQR = np.linalg.solve(R, Q.T @ y)

print("lamda = ", lamdaQR)


def f(x): return lamdaQR[0] * x**2 + lamdaQR[1] * x + lamdaQR[2]


print("F(x) = ", f(x))

plt.title("Aufgabe 1a")
plt.plot(x, y, 'o', label="Stützstellen")
plt.plot(x, f(x), label="Normalgleichung")
plt.legend()
plt.show()


condR = np.linalg.norm(R, np.inf) * np.linalg.norm(np.linalg.inv(R), np.inf)
print("cond(R) = ", condR)

def E(x): return np.linalg.norm(y - f(x))**2
print("Fehlerfunktional: ", E(x))