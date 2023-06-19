import numpy as np
import matplotlib.pyplot as plt

x = np.array([0.0, 10.0, 20.0, 30.0, 40.0, 50.0,
             60.0, 70.0, 80.0, 90.0, 100.0, 110.0])
y = np.array([76.0, 92.0, 106.0, 123.0, 137.0, 151.0,
             179.0, 203.0, 227.0, 250.0, 281.0, 309.0])


def f1(x): return x**3
def f2(x): return x**2
def f3(x): return x
def f4(x): return np.ones_like(x)


def p1(): return x**2
def p2(): return x
def p3(): return np.ones_like(x)


A1 = np.array([f1(x), f2(x), f3(x), f4(x)]).T
A2 = np.array([p1(), p2(), p3()]).T

[Q, R] = np.linalg.qr(A1)
lamda1 = np.linalg.solve(R, Q.T @ y)

print("lamda = ", lamda1)  # Lösung a


def f(x): return lamda1[0] * x**3 + lamda1[1] * \
    x**2 + lamda1[2] * x + lamda1[3]


[Q2, R2] = np.linalg.qr(A2)
lamda2 = np.linalg.solve(R2, Q2.T @ y)

print("lamda = ", lamda2)  # Lösung b


def p(x): return lamda2[0] * x**2 + lamda2[1] * x + lamda2[2]


print("F(x) = ", f(x))
print("P(x) = ", p(x))

plt.title("Aufgabe 1a")
plt.plot(x, y, 'o', label="Stützstellen")
plt.plot(x, f(x), label="Normalgleichung 1")
plt.plot(x, p(x), label="Normalgleichung 2")
plt.legend()
plt.show()


def E(x): return np.linalg.norm(y - f(x))**2
def E2(x): return np.linalg.norm(y - p(x))**2


print("Fehlerfunktional: ", E(x))
print("Fehlerfunktional 2: ", E2(x))
