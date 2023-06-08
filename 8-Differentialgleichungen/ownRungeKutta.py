import numpy as np

# Butcher-Tableau
C = np.array([0.25,  0.5,  0.5,  0.75])  # Spalte
A = np.array([[0.,   0.,     0.],  # Matrix
              [0.25, 0.,    0.],
              [0.5,  0.5,    0.],
              [0.75,  0.75,  0.75]])
B = np.array([1./10., 4./10., 4./10., 1./10.])  # Gewichtung


def customRungeKutta(f, a, b, n, y0):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = np.zeros(n+1)
    y[0] = y0
    for i in range(n):
        k1 = f(x[i] + C[0], y[i])
        k2 = f(x[i] + C[1]*h, y[i] + h*(A[1, 0]*k1))
        k3 = f(x[i] + C[2]*h, y[i] + h*(A[2, 0]*k1 + A[2, 1]*k2))
        k4 = f(x[i] + C[3]*h, y[i] + h*(A[3, 0]*k1 + A[3, 1]*k2 + A[3, 2]*k3))
        y[i+1] = y[i] + h*(B[0]*k1+B[1]*k2+B[2]*k3+B[3]*k4)
    return [x, y]


def f(x, y):
    return 1 - y/x


a = 1
b = 6
n = int((b-a)/0.01)
y0 = 5
x, y_cust = customRungeKutta(f, a, b, n, y0)

print(y_cust)
