import numpy as np
import sympy as sy


def elimination(row, col, A, b):
    factor = A[col, row]/A[row, row]
    L = A
    A[col, row:] = A[col, row:] - factor*A[row, row:]
    b[col] = b[col] - factor*b[row]
    print("Gaus Zeilen A Elimination mit Faktor ", row +
          1, "x", col + 1, ": ", factor)
    print("z", col+1, "-", factor, "z", row+1, "\n", A, b)


def swapRows(row, col, A, b, rowSwapped):
    rowWithMaxValue = row + np.argmax(abs(A[row:, row]))  # Determine max row
    if A[rowWithMaxValue, col] == 0:
        return Exception("Gleichung nicht eindeutig")
    if rowWithMaxValue != row:
        A[[rowWithMaxValue, row]] = A[[row, rowWithMaxValue]]
        b[[rowWithMaxValue, row]] = b[[row, rowWithMaxValue]]
        rowSwapped += 1
        print("Gaus Zeilen A Vertauschung ", row,
              "mit:", rowWithMaxValue, "\n", A, b)


def pivot(row, col, A, b, rowSwapped):
    swapRows(row, col, A, b, rowSwapped)


def rückwärtseinsetzten(A, b):
    n = np.shape(A)[0]
    x = np.zeros(n)
    for row in range(n-1, -1, -1):
        x[row] = (b[row] - np.dot(A[row, row+1:], x[row+1:]))/A[row, row]
    return x


def derterminant(A, rowSwapped):
    det = (-1)**rowSwapped * np.prod(np.diag(A))
    return det


def gauss(A, b):
    A = np.copy(A)  # necessary to prevent changes in the original matrix A_in
    A = A.astype('float64')  # change to float
    b = np.copy(b)  # necessary to prevent changes in the original matrix b_in
    b = b.astype('float64')  # change to float
    rowSwapped = 0
    n = np.shape(A)[0]

    if n != np.shape(A)[1]:
        raise Exception('Matrix is not square')

    for row in np.arange(0, n-1):
        for col in np.arange(row+1, n):
            #pivot(row, col, A, b, rowSwapped)
            if A[row, row] == 0:
                swapRows(row, col, A, b, rowSwapped)
            elimination(row, col, A, b)
    x = rückwärtseinsetzten(A, b)
    det = derterminant(A, rowSwapped)

    return (A, b, x, det)


Aorg = np.array([[1.0, 5.0, 6.0], [7.0, 9.0, 6.0], [2.0, 3.0, 4.0]])
borg = np.array([29.0, 43.0, 20.0])
[A, b, x, det] = gauss(Aorg, borg)
print("------------------")
print("Solution of the linear system Ax = b")
print("A = \n", A)
print("b = ", b)
print("x = ", x)
print("det(A) = ", det)
