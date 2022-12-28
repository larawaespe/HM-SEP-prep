import numpy as np


def isDagonalDominantRow(A):
    n = A.shape[0]
    for row in range(0, n):
        sum = 0
        for column in range(0, n):
            if row != column:
                #print("A[row][column]: ", A[row][column])
                sum += abs(A[row][column])
        #print("abs(A[row][row]) < sum: ", abs(A[row][row]), "<", sum)
        if abs(A[row][row]) <= sum:
            return False

    return True


def isDagonalDominantColumn(A):
    n = A.shape[0]
    for column in range(0, n):
        sum = 0
        for row in range(0, n):
            if row != column:
                #print("A[row][column]: ", A[row][j])
                sum += abs(A[row][column])
        #print("abs(A[column][column]) < sum: ", abs(A[column][column]), "<", sum)
        if abs(A[column][column]) <= sum:
            return False
    return True


A1 = np.array([[-4, 2, 1],
              [1, 5, -2],
              [2, -1, 6]])

A2 = np.array([[-4, 2, 3],
              [1, 5, -2],
              [2, -1, 6]])

A3 = np.array([[6, 3, -2],
              [2, -5, 1],
              [1, 2, 4]])

A4 = np.array([[-10, 1, -9],
              [2, 8, -2],
              [2, -2, 5]], dtype=np.float64)

A = np.copy(A2)  # gewünschte Matrix auswählen
print("Eines der Beiden muss True sein für Diagonaldominanz: ")
print("Zeilen : ", isDagonalDominantRow(A))
print("Spalten : ", isDagonalDominantColumn(A))
print("Diagonaldominanz: ", isDagonalDominantRow(
    A) or isDagonalDominantColumn(A))
