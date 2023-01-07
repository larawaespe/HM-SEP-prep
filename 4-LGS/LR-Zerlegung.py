import numpy as np
import sympy as sy


def elimination(row, col, A, b, L):
    factor = A[col, row]/A[row, row]
    L[col, row] = factor
    A[col, row:] = A[col, row:] - factor*A[row, row:]
    # b[col] = b[col] - factor*b[row] #b bei LR nicht rechnen sonst bereits y (vorwärts einsetzen)
    print("Gaus Zeilen A Elimination mit Faktor ", row +
          1, "x", col + 1, ": ", factor)
    print("z", col+1, "-", factor, "z", row+1, "\n", A, b)
    print("L: \n", L)


def swapRows(row, col, A, b, P, L, rowSwapped):
    rowWithMaxValue = row + np.argmax(abs(A[row:, row]))  # Determine max row
    if A[rowWithMaxValue, col] == 0:
        return Exception("Gleichung nicht eindeutig")
    if rowWithMaxValue != row:
        A[[rowWithMaxValue, row]] = A[[row, rowWithMaxValue]]
        # b[[rowWithMaxValue, row]] = b[[row, rowWithMaxValue]] #b bei LR nicht rechnen sonst bereits y (vorwärts einsetzen)
        P[[rowWithMaxValue, row]] = P[[row, rowWithMaxValue]]
        L[[rowWithMaxValue, row]] = L[[row, rowWithMaxValue]]
        rowSwapped += 1
        print("Gaus Zeilen A Vertauschung ", row,
              "mit:", rowWithMaxValue, "\n", A, b)
        print("Permutation Matrix P: \n", P)


def vorwärtsEinsetzen(L, P, b):
    #e = sy.Symbol('e')
    b = P@b
    n = np.shape(L)[0]
    y = np.zeros(n)
    #y = np.array([e, 0, 0])
    #y[0] = 0
    for row in np.arange(0, n):
        y[row] = (b[row] - L[row, 0:row] @ y[0:row])/L[row, row]
    print("y: ", y)
    return y


def rückwärtseinsetzen(R, y):
    #e = sy.Symbol('e')
    n = np.shape(R)[0]
    x = np.zeros(n)
    #x = np.array([0, 0, e])
    #x[2] = 0
    for row in np.arange(n-1, -1, -1):
        x[row] = (y[row] - R[row, row+1:] @ x[row+1:])/R[row, row]
    return x


def LR_Zerlegung(A, b):

    A = np.copy(A)  # necessary to prevent changes in the original matrix A_in
    A = A.astype('float64')  # change to float auskommentiern wenn symbols
    b = np.copy(b)  # necessary to prevent changes in the original matrix b_in
    b = b.astype('float64')  # change to float auskommentiern wenn symbols
    rowSwapped = 0

    n = np.shape(A)[0]
    L = np.zeros((n, n), dtype=np.float64)
    P = np.eye(n)
    # L = np.array([[e, 0, 0],  # Ersetzten
    #              [0, 0, 0],
    #              [0, 0, 0]])
    # L[0][0] = 0  # Ersetzten

    if n != np.shape(A)[1]:
        raise Exception('Matrix is not square')

    for row in np.arange(0, n-1):
        swapRows(row, row+1, A, b, P, L, rowSwapped)
        for col in np.arange(row+1, n):
            elimination(row, col, A, b, L)
    L = L + np.eye(n)  # add ones to diagonal
    y = vorwärtsEinsetzen(L, P, b)
    x = rückwärtseinsetzen(A, y)
    return A, b, L, P, x


Aorg = np.array([[3, 9, 12, 12], [-2, -5, 7, 2],
                [6, 12, 18, 6], [3, 7, 38, 14]])
borg = np.array([51, 2, 54, 79])
#e = sy.Symbol('e')
# Aorg = np.array([[1, 1, 1],
#                 [2, 2+e, 5],
#                 [4, 6, 8]])
#borg = np.array([e, 0, 0])
#borg[0] = 1

[R, b, L, P, x] = LR_Zerlegung(Aorg, borg)
print("R = ", R)
print("b = ", b)
print("L = ", L)
print("P = ", P)
print("Folgende 2 Matrizen sollten gleich sein:")
print("P * A = ", P@Aorg)
print("L * R = ", L@R)
print("Solution:")
print("x = ", x)

# print('auf2')
# e = 2**(-52)
# L = np.array([[1, 0, 0], [2, 1, 0], [4, 2/e, 1]])
# R = np.array([[1, 1, 1], [0, e, 3], [0, 0, 4-6/e]])
# b = np.array([1, 0, 0])
# y = np.linalg.solve(L, b)
# print('y', y)
# print('x', np.linalg.solve(R, y))

# print('auf3')
# A = np.array([[1, 1, 1], [2, 2+e, 5], [4, 6, 8]])
# print(np.linalg.solve(A, b))
# Bei A wird 2 + eps gerechnet und das gibt wieder 2 -> es passiert eine Auslöschung
