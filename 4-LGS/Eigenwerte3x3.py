import numpy as np
from sympy import *

a = Symbol('a')
y = Symbol('y')
A = np.array([[3-y, 0, 0],
              [1, 3-y, 0],
              [0, 0, 6-y]])
B = np.array([[a-y, 1, 0],
              [1, a-y, 2],
              [0, 2, a-y]])
I = np.zeros([len(A), len(A)])


def determinanteFunktion(A):
    a1 = A[0][0]*A[1][1]*A[2][2]
    print("a1: ", a1)
    a2 = A[0][1]*A[1][2]*A[2][0]
    print("a2: ", a2)
    a3 = A[0][2]*A[1][0]*A[2][1]
    print("a3: ", a3)
    b1 = A[2][0]*A[1][1]*A[0][2]
    print("b1: ", b1)
    b2 = A[2][1]*A[1][2]*A[0][0]
    print("b2: ", b2)
    b3 = A[2][2]*A[1][0]*A[0][1]
    print("b3: ", b3)
    function = a1 + a2 + a3 - b1 - b2 - b3
    print(function)
    return function


function = determinanteFunktion(A)
eig = solve(function, y)
print("Eigenverktoren", eig)
print("Supr: ", sum(eig))
print("det: ", factor(expand(prod(eig))))
A = np.array([[3, 0, 0],
              [1, 3, 0],
              [0, 0, 6]])
print(A - 6*np.eye(3))
