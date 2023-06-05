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
import sympy as sy


def QR_Zerlegung(A):
    b = sy.Symbol('a')
    A = np.copy(A)  # necessary to prevent changes in the original matrix A_in
    # A = A.astype('float64')  # change to float

    n = np.shape(A)[0]

    if n != np.shape(A)[1]:
        raise Exception('Matrix is not square')

    Q = np.array([[b, 0], [0, 1]])
    Q[0][0] = 1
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
        print("v", v)
        u = 1/np.linalg.norm(v) * v
        print("u", u)
        H = np.eye(n-row) - 2 * u@u.T
        print("H", H)
        Qi = np.eye(n)
        Qi[row:, row:] = H
        R = Qi@R
        print("R", R)
        Q = Q@Qi.T
        print("Q", Q)

    return (Q, R)


def rueckwärtseinsetzen(R, x, currentZeile):
    result = 0
    for j in np.arange(currentZeile + 1, np.shape(R)[0], 1):
        result += R[currentZeile, j]*x[j]
        if j != np.shape(R)[0]-1:
            rueckwärtseinsetzen(R, x, j)
    return result

# b


a = sy.Symbol('a')
A = np.array([[4, a], [-3, a]])
b = np.array([[a], [-2]])
b[0][0] = 1
[Q, R] = QR_Zerlegung(A)
print("Q = ", Q)
print("R = ", R)
print(Q.T@b)


QTb = Q.T@b

x = np.zeros((A.shape[0], 1))

for i in np.arange(A.shape[0]-1, -1, -1):
    x[i] = (QTb[i] - rueckwärtseinsetzen(R, x, i))/R[i, i]

print("x = ", x)

print("np.linalg.qr:", np.linalg.qr(A))


# np.linalg.qr ist um ein vielfaches schneller als die QR-Faktorisierung
