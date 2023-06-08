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

lambaSolve = np.linalg.solve(A.T @ A, A.T @ y)

print("lambaSolve = ", lambaSolve)


def d(x): return lambaSolve[0] * x**2 + lambaSolve[1] * x + lambaSolve[2]


print("F(x) = ", d(x))

plt.title("Aufgabe 1a")
plt.plot(x, y, 'o', label="Stützstellen")
plt.plot(x, d(x), label="Normalgleichung")
plt.legend()
plt.show()


cond = np.linalg.norm(A.T @ A, np.inf) * \
    np.linalg.norm(np.linalg.inv(A.T @ A), np.inf)
print("cond(A) = ", cond)


def E(x): return np.linalg.norm(y - d(x))**2
def E2(): return np.linalg.norm(y-A@lambaSolve)**2
def E3(x): return np.sum((y[:]-d(x[:]))**2)


print("Fehlerfunktional: ||y-f(x)||2**2     = ", E(x))
print("Fehlerfunktional: ||y-A*lamda||2**2  = ", E2())
print("Fehlerfunktional: sum(yi - f(xi)**2) = ", E3(x))  # ungenauer
