import numpy as np
import sympy as sy


def Jacobi(A, b, x0, tol):
    D = np.diag(np.diag(A))
    L = np.tril(A, -1)
    R = np.triu(A, 1)
    Dinvers = np.linalg.inv(D)  # if only numbers are used
    print("D: ", D)
    print("L: ", L)
    print("R: ", R)
    print("Dinvers: ", Dinvers)

    counter = 1  # Weil bereitss erste Rechnung stattfindet
    xnalt = x0
    xn = -Dinvers @ (L + R) @ x0 + Dinvers @ b
    print("Schritt ", counter)
    print("xn: ", xn)

    while calculate_a_posteriori(Dinvers, L, R, xnalt, xn) > tol:

        xnalt = np.copy(xn)
        xn = -Dinvers @ (L + R) @ xn + Dinvers @ b
        counter += 1
        print("Schritt ", counter)
        print("xn: ", xn)
    return xn, counter


def calculate_a_posteriori(Dinvers, L, R, xn, xnalt):
    B = -Dinvers@(L+R)
    BNorm = np.linalg.norm(B, 1)
    xNorm = np.linalg.norm(xn-xnalt, 1)
    print("a posteriori: ", BNorm / (1-BNorm) * xNorm)
    return BNorm / (1-BNorm) * xNorm


# Achtung diagonalen dürfen nicht 0 sein

A = np.array([[1, 0.3, 0, -0.3], [0.3, 1, -0.3, 0],
             [0, -0.3, 1, 0.3], [-0.3, 0, 0.3, 1]])  # Ersetzten
b = np.array([2.3, -1.3, 2.7, -1.7])  # Ersetzten
x0 = np.array([-1, -1, 1, -1])
tol = 1e-3  # Ersetzten
[x, counter] = Jacobi(A, b, x0, tol)
print("--------------------")

print("tatsächliche Anzahl Schritte: ", counter)
print("Solution")
print("x: ", x)
# gleich wie hintere Zahl bei tol einsetzten
print("x rounded with tol: ", np.matrix.round(x, 3))
