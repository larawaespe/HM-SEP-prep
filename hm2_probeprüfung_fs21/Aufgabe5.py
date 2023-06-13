import numpy as np
import matplotlib.pyplot as plt

# Butcher-Tableau
C = np.array([0,  1./3.,  2./3.])  # Spalte
A = np.array([[0.,   0.,     0.],  # Matrix
              [1./3., 0.,    0.],
              [0.,  2./3.,    0.]])
B = np.array([1./4., 0., 3./4.])  # Gewichtung


def customRungeKutta(f, a, b, n, y0):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = np.zeros(n+1)
    y[0] = y0
    for i in range(n):
        k1 = f(x[i] + C[0], y[i])
        k2 = f(x[i] + C[1]*h, y[i] + h*(A[1, 0]*k1))
        k3 = f(x[i] + C[2]*h, y[i] + h*(A[2, 0]*k1 + A[2, 1]*k2))
        y[i+1] = y[i] + h*(B[0]*k1+B[1]*k2+B[2]*k3)
    return [x, y]


def f(x, y):
    return x/y


a = 2
b = 5
n = int((b-a)/0.1)
y0 = 1
x, y_cust = customRungeKutta(f, a, b, n, y0)


print("REsultat: ", y_cust[n])
def yExakt(x): return np.sqrt(x**2 - 3)


plt.plot(x, y_cust, label="y(x)")
plt.grid()
plt.legend()
plt.show()

x, y_cust1 = customRungeKutta(f, a, b, int((b-a)/1), y0)
x, y_cust2 = customRungeKutta(f, a, b, int((b-a)/0.1), y0)
x, y_cust3 = customRungeKutta(f, a, b, int((b-a)/0.01), y0)
x, y_cust4 = customRungeKutta(f, a, b, int((b-a)/0.001), y0)
errors = np.array([np.abs(y_cust1[-1] - yExakt(5)), np.abs(y_cust2[-1] - yExakt(5)),
                  np.abs(y_cust3[-1] - yExakt(5)), np.abs(y_cust4[-1] - yExakt(5))])
print("Fehler: ", errors)
x = np.array([1, 0.1, 0.01, 0.001])
plt.loglog(x, errors)
plt.grid()
plt.show()
