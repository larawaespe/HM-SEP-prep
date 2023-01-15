import numpy as np


def Gauss_Seidel(A, b, x0, tol):
    D = np.diag(np.diag(A))
    print("D: ", D)
    L = np.tril(A, -1)
    print("L: ", L)
    R = np.triu(A, 1)
    print("R: ", R)
    print("D+L: ", D+L)
    DLinvers = np.linalg.inv(D+L)
    print("DLinvers: ", DLinvers)

    counter = 1  # Weil bereits erste Rechnung stattfindet
    xnalt = x0
    xn = -DLinvers @ R @ x0 + DLinvers @ b
    print("Schritt ", counter)
    print("xn: ", xn)
    apriori = calculate_a_priori(DLinvers, R, xnalt, xn, tol)
    # 2*apriori damit sicher nicht endlos schleife 2* ist ein Schätzwert
    while calculate_a_posteriori(DLinvers, R, xnalt, xn) > tol and counter < 2*apriori:
        # for i in range(0, 5): #switch to loop
        xnalt = np.copy(xn)
        xn = -DLinvers @ R @ xn + DLinvers @ b
        counter += 1
        print("Schritt ", counter)
        # print("Schritt ", i + 1)#switch to loop
        print("xn: ", xn)
    return xn, apriori, counter


def calculate_a_priori(DLinvers, R, x0, x1, tol):
    B = -DLinvers@R
    BNorm = np.linalg.norm(B, np.inf)
    xNorm = np.linalg.norm(x1-x0, np.inf)
    print("B anziehender Fixpunkt wenn Bnorm < 1: ", BNorm)
    return np.abs(np.log(tol * (1-BNorm) / (xNorm))/np.log(BNorm))


def calculate_a_posteriori(DLinvers, R, xn, xnalt):
    B = -DLinvers@R
    BNorm = np.linalg.norm(B, np.inf)
    xNorm = np.linalg.norm(xn-xnalt, np.inf)
    print("a posteriori: ", BNorm / (1-BNorm) * xNorm)
    return BNorm / (1-BNorm) * xNorm


# Achtung Diagonal elemente dürfen nicht 0 sein, zeilenn vertauschen damit alle besetzt
A = np.array([[15, 0, 1], [1, 3, 7], [0, 1, 6]])  # Ersetzten
b = np.array([21, 67, 44])  # Ersetzten
x0 = np.zeros(b.shape)
tol = 1e-4  # Ersetzten
[x, apriori, counter] = Gauss_Seidel(A, b, x0, tol)
print("--------------------")
print("apriori anzahl schritte bis Fehler <= tol: ", apriori)
print("tatsächliche Anzahl Schritte: ", counter)
print("Solution")
print("x: ", x)
# gleich wie hintere Zahl bei tol einsetzten
print("x rounded with tol: ", np.matrix.round(x, 4))
print("solution exact: ", np.linalg.solve(A, b))
print("total error: ", np.linalg.norm(np.linalg.solve(A, b) - x, np.inf))
print("falls Löung nicht korrrekt Diagonaldominanz prüfen, falls nicht vorhanden konvergiert GaussSeidel nicht")
