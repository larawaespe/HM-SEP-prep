from cProfile import label

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([0.54, 0.44, 0.28, 0.18, 0.12, 0.08])

# 2a)
n = len(x)
A = np.array([x**4, x**3, x**2, x, np.ones(n)]).T  # Polynom 4. Grades
P = np.linalg.solve(A.T @ A, A.T @ y)
print("P: ", P)  # Koeffizienten des Polynoms

# 2b)
Ab = np.array([x**2, np.ones(x.size)]).T
[Q, R] = np.linalg.qr(Ab)
P2 = np.linalg.solve(R, Q.T @ (1/y))
print("Konstanten a & b:", P2)

# 2c)
x_new = np.arange(0, 5.1, 0.1)
y_new = np.polyval(P, x_new)
y_new2 = np.polyval(P2, x_new)
plt.plot(x_new, y_new, label="a")
plt.plot(x_new, y_new2, label="b")
plt.plot(x, y, 'o', label="Stützstellen")
plt.legend()
plt.grid()
plt.show()

# 2d)

print("Fehlerfunktional a: ", np.linalg.norm(y-A@P)**2)
print("Fehlerfunktional b: ", np.linalg.norm(y-Ab@P2)**2)
