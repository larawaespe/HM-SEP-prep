# -*- coding: utf-8 -*-
"""
Created on Sat Nov  7 13:26:09 2020

Höhere Mathematik 1, Serie 8, Gerüst für Aufgabe 2

Description: calculates the QR factorization of A so that A = QR
Input Parameters: A: array, n*n matrix
Output Parameters: Q : n*n orthogonal matrix
                   R : n*n upper right triangular matrix            
Remarks: none
Example: A = np.array([[1,2,-1],[4,-2,6],[3,1,0]]) 
        [Q,R]=Serie8_Aufg2(A)

@author: knaa
"""

import numpy as np
import timeit


def QR_Zerlegung(A):

    A = np.copy(A)  # necessary to prevent changes in the original matrix A_in
    A = A.astype('float64')  # change to float

    n = np.shape(A)[0]

    if n != np.shape(A)[1]:
        raise Exception('Matrix is not square')

    Q = np.eye(n)
    R = A

    for row in np.arange(0, n-1):
        a = np.copy(R[row:n, row]).reshape(n-row, 1)
        e = np.eye(n-row)[:, 0].reshape(n-row, 1)
        length_a = np.linalg.norm(a)
        if a[0] >= 0:
            sig = 1
        else:
            sig = -1
        v = a + sig * length_a * e
        u = 1/np.linalg.norm(v) * v
        H = np.eye(n-row) - 2 * u@u.T
        Qi = np.eye(n)
        Qi[row:, row:] = H
        R = Qi@R
        Q = Q@Qi.T

    return (Q, R)


def rueckwärtseinsetzen(R, x, currentZeile):
    result = 0
    for j in np.arange(currentZeile + 1, np.shape(R)[0], 1):
        result += R[currentZeile, j]*x[j]
        if j != np.shape(R)[0]-1:
            rueckwärtseinsetzen(R, x, j)
    return result

# b


A = np.array([[1, -2, 3], [-5, 4, 1], [2, -1, 3]])
b = np.array([[1], [9], [5]])
[Q, R] = QR_Zerlegung(A)
print("Q = ", Q)
print("R = ", R)


QTb = Q.T@b

x = np.zeros((A.shape[0], 1))

for i in np.arange(A.shape[0]-1, -1, -1):
    x[i] = (QTb[i] - rueckwärtseinsetzen(R, x, i))/R[i, i]

print("x = ", x)

print("np.linalg.qr:", np.linalg.qr(A))


# np.linalg.qr ist um ein vielfaches schneller als die QR-Faktorisierung
