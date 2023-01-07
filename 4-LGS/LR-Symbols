import numpy as np
import sympy as sy

A = np.array([[20, 10, 0],
              [50, 30, 20],
              [200, 150, 100]], dtype=np.float64)
b = np.array([150, 470, 2150], dtype=np.float64)

A = np.array([[-1, 2, 3, 2, 5, 4, 3, -1],
              [3, 4, 2, 1, 0, 2, 3, 8],
              [2, 7, 5, -1, 2, 1, 3, 5],
              [3, 1, 2, 6, -3, 7, 2, -2],
              [5, 2, 0, 8, 7, 6, 1, 3],
              [-1, 3, 2, 3, 5, 3, 1, 4],
              [8, 7, 3, 6, 4, 9, 7, 9],
              [-3, 14, -2, 1, 0, -2, 10, 5]], np.float64)

b = np.array([-11, 103, 53, -20, 95, 78, 131, -26], np.float64)

A = np.array([[-5, -2, -1], [11, 5, 4], [-1, -1, -2]], np.float64)
b = np.zeros(3)


e = sy.Symbol('e')
A = np.array([[1, 1, 1],
              [2, 2+e, 5],
              [4, 6, 8]])
b = np.array([1+e, 0, 0])
b[0] = 1

n = A.shape[0]
L = np.zeros((n, n), dtype=np.float64)
P = np.eye(n)
rowSwaped = 0
L = np.array([[e, 0, 0],  # Ersetzten
              [0, 0, 0],
              [0, 0, 0]])
L[0][0] = 0  # Ersetzten


def eliminationOfRow(zeile, spalte):
    L[zeile, spalte] = A[zeile, spalte]/A[spalte, spalte]
    for j in range(spalte, n):
        A[zeile, j] -= L[zeile, spalte] * A[spalte, j]
    b[zeile] -= L[zeile, spalte] * b[spalte]
    print("Gaus Zeilen A Elimination mit Faktor ", zeile + 1,
          "x", spalte + 1, ": ", L[zeile, spalte], "\n", A, b)


def swapRows(column, rowSwaped):
    rowWithMaxValue = column + \
        np.argmax(abs(A[column:, column]))  # Determine max row
    # swap Rows
    A[[column, rowWithMaxValue]] = A[[rowWithMaxValue, column]]
    L[[column, rowWithMaxValue]] = L[[rowWithMaxValue, column]]
    b[[column, rowWithMaxValue]] = b[[rowWithMaxValue, column]]
    # Update Permutation Matrix
    P[[column, rowWithMaxValue]] = P[[rowWithMaxValue, column]]
    if (rowWithMaxValue != column):
        print("rows Swaped")
        print(A)
        print("b: ", b)
        rowSwaped += 1
    return rowSwaped


# Eliminate all Rows
print("Dimension ", A.shape[0], " x ", A.shape[1])
for spalte in range(0, n - 1):
    #rowSwaped = swapRows(spalte, rowSwaped)
    for zeile in range(spalte + 1, n):
        eliminationOfRow(zeile, spalte)

R = A
np.fill_diagonal(L, 1)  # Normate Matrix fill diagonal with 1

# Lösungsvektor Rückwärtzseinsetzten
# erster Wert
x = np.zeros(n)
x = np.array([e, 0, 0])  # Ersetzten
x[0] = 0  # Ersetzten
x[n-1] = b[n-1] / R[n-1, n-1]

# ALle Zeilen ausser die letzte werden verarbeitet
for zeile in range(n-2, -1, -1):
    x[zeile] = (b[zeile]-R[zeile, zeile+1:]@x[zeile+1:])/R[zeile, zeile]

# Determinate
determinate = 0
for diagonalElement in range(0, n):
    if determinate == 0:
        determinate = A[diagonalElement, diagonalElement]
    else:
        determinate = A[diagonalElement, diagonalElement] * determinate

determinate = (-1)**rowSwaped * determinate

print("Unter Dreiecksmatrix : L")
print(L)
print("Obere Dreiecksmatrix : R")
print(R)
print("Lösungsvektor: ")
print(x)
print("Determinante ", determinate)
print("Permutationsmatrix ")
print(P)
print("Anzahl Zeihlen vertauscht: ", rowSwaped)
