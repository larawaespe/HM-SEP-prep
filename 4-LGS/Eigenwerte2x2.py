
import numpy as np
import sympy as sy
from scipy.linalg import lu
import pprint

y = sy.Symbol('y')

AOrig = np.array([[13, -4],
                  [30, -9]])
A = np.array([[13-y, -4],
              [30, -9-y]])
b = np.array([0, 0])
print(np.linalg.eig(AOrig))

n = 2

function = A[0][0] * A[1][1] - (A[0][1] * A[1][0])
eig = sy.solve(function, y)
zwischenl = sy.expand(function)


print("function", function)
print("zwischenl, charakteristisches Polynom", zwischenl)
print("ch. polynom ausgeklammert", sy.factor(zwischenl))
print("eig", eig)
print("------------------")

AOrig = AOrig.astype('float64')

print("Wenn alles verschiedene Eigenwerte sind dann Rg kleiner als 2")
print("Wenn die 2. Zeilen 0,0 Rg = 1")
print("Eigenwert 1:", eig[0])
first = AOrig-eig[0]*np.eye(n)
print("first", first)
z2First = first[1] - (first[1][0] / first[0][0]) * first[0]
print("z2First", z2First)
print("Wenn die 2. Zeile 0,0, x2 bel bestimmbar")
print("gute Zahl(x2) finden damit * diese Zahl(x1) ganze Zahl gibt: ",
      -1 * first[0][1]/first[0][0])

print("\nEigenwert 2:", eig[1])
second = AOrig-eig[1]*np.eye(n)
print("second", second)
z2Second = second[1] - (second[1][0] / second[0][0]) * second[0]
print("z2Second", z2Second)
print("Wenn die 2. Zeile 0,0, x2 bel bestimmbar")
print("gute Zahl(x2) finden damit * diese Zahl(x1) ganze Zahl gibt: ",
      -1 * second[0][1]/second[0][0]) <

print('------------------')
# [x, A] = lu(AOrig, permute_l=True)
# print("gaus: \n", A)

print("Eig: ", np.linalg.eig(AOrig))


L = np.array([[y, 0],
              [0, 0]])
L[0][0] = 0


n = A.shape[0]
L = np.zeros((n, n))
P = np.eye(n)

L = np.array([[y, 0],
              [0, 0]])
L[0][0] = 0


def eliminationOfRow(zeile, spalte):
    L[zeile, spalte] = A[zeile, spalte]/A[spalte, spalte]
    for j in range(spalte, n):
        A[zeile, j] -= L[zeile, spalte] * A[spalte, j]
    b[zeile] -= L[zeile, spalte] * b[spalte]
    print("Gaus Zeilen A Elimination mit Faktor ", zeile + 1,
          "x", spalte + 1, ": ", L[zeile, spalte], "\n", A, b)


# Eliminate all Rows
print("Dimension ", A.shape[0], " x ", A.shape[1])
for spalte in range(0, n - 1):
    for zeile in range(spalte + 1, n):
        eliminationOfRow(zeile, spalte)

R = A
np.fill_diagonal(L, 1)  # Normate Matrix fill diagonal with 1

# Lösungsvektor Rückwärtzseinsetzten
# erster Wert
x = np.zeros(n)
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


print("Unter Dreiecksmatrix : L")
print(L)
print("Obere Dreiecksmatrix : R")
print(R)
print("Lösungsvektor: ")
print(x)
print("Determinante ", determinate)
