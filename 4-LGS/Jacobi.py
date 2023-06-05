import numpy as np
import sympy as sy


def Jacobi(A, b, x0, tol):
    D = np.diag(np.diag(A))
    L = np.tril(A, -1)
    R = np.triu(A, 1)
    # Dinvers = np.linalg.inv(D)  # if only numbers are used
    Dinvers = sy.Matrix(D).inv()  # if symbols are used
    print("D: ", D)
    print("L: ", L)
    print("R: ", R)
    print("Dinvers: ", Dinvers)

    counter = 1  # Weil bereitss erste Rechnung stattfindet
    xnalt = x0
    print((L+R) + x0)
    print(Dinvers @ b)
    xn = -Dinvers @ (L + R) @ x0 + Dinvers @ b
    print("Schritt ", counter)
    print("xn: ", xn)
    print("xn as vec", xn[0])
    print("xn as vec", xn[1])
    print("xn as vec", xn[2])
    print("xn as vec", xn[3])
    apriori = 0  # if symbols are used apriori not possible
    # if only numbers are used
    #apriori = calculate_a_priori(Dinvers, L, R, xnalt, xn, tol)
    # 2*apriori damit sicher nicht endlos schleife 2* ist ein Schätzwert
    # while calculate_a_posteriori(Dinvers, L, R, xnalt, xn) > tol and counter < 2*apriori:
    for i in range(0, 1):  # if symbols are used
        xnalt = np.copy(xn)
        xn = -Dinvers @ (L + R) @ xn + Dinvers @ b
        counter += 1
        print("Schritt ", counter)
        print("xn: ", xn)
    return xn, apriori, counter


def calculate_a_priori(Dinvers, L, R, x0, x1, tol):
    B = -Dinvers@(L+R)
    BNorm = np.linalg.norm(B, np.inf)
    xNorm = np.linalg.norm(x1-x0, np.inf)
    print("B anziehender Fixpunkt wenn Bnorm < 1: ", BNorm)
    return np.abs(np.log(tol * (1-BNorm) / (xNorm))/np.log(BNorm))


def calculate_a_posteriori(Dinvers, L, R, xn, xnalt):
    B = -Dinvers@(L+R)
    BNorm = np.linalg.norm(B, np.inf)
    xNorm = np.linalg.norm(xn-xnalt, np.inf)
    print("a posteriori: ", BNorm / (1-BNorm) * xNorm)
    return BNorm / (1-BNorm) * xNorm


# Achtung diagonalen dürfen nicht 0 sein
a = sy.Symbol('a')
A = np.array([[1, a, 0, -a], [a, 1, -a, 0],
             [0, -a, 1, a], [-a, 0, a, 1]])  # Ersetzten
b = np.array([2.3, -1.3, 2.7, -1.7])  # Ersetzten
x0 = np.array([-1, -1, 1, -1])
tol = 1e-4  # Ersetzten
[x, apriori, counter] = Jacobi(A, b, x0, tol)
print("--------------------")
print("apriori anzahl schritte bis Fehler <= tol: ", apriori)
print("tatsächliche Anzahl Schritte: ", counter)
print("Solution")
print("x: ", x)
# gleich wie hintere Zahl bei tol einsetzten
print("x rounded with tol: ", np.matrix.round(x, 4))
print("solution exact: ", np.linalg.solve(A, b))
print("total error: ", np.linalg.norm(np.linalg.solve(A, b) - x, np.inf))
print("falls Löung nicht korrrekt Diagonaldominanz prüfen, falls nicht vorhanden konvergiert Jacobi nicht")
