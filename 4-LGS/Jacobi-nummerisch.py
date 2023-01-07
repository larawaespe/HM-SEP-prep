import numpy as np


A = np.array([[4, - 1,  0,  0,  0,  0],
              [-1,  4, - 1,  0,  0,  0],
              [0, - 1,  4, - 1,  0,  0],
              [0,  0, - 1,  4, - 1,  0],
              [0,  0,  0, - 1,  4, - 1],
              [0,  0,  0,  0, - 1,  4]], dtype=np.float64)
print(np.linalg.norm(A, np.inf))
b = np.array([4, 0, 0, 0, 0, 4], dtype=np.float64)


def jacobi(A, b, x0, tol):
    x1 = np.copy(x0)
    xn = np.zeros_like(b, dtype=np.float64)
    xSave = np.copy(x0)
    xPrev = np.copy(x0)
    n = 0
    n2 = 0
    dimension = A.shape[0]
    while (calcDevation(A, xn, xPrev, "jacobi") > tol or n == 0):
        # for i in range(11):  # switch to loop
        xPrev = np.copy(xn)
        for i in range(0, dimension):
            sumRow = 0.0
            for j in range(0, dimension):
                if (j != i):
                    sumRow += A[i][j]*xSave[j]
            xn[i] = ((b[i] - sumRow) / A[i][i])
        xSave = np.copy(xn)
        print("Iteration : ", n, " res : ", xn)
        if (n == 0):
            x1 = np.copy(xn)
        n += 1

    n2 = calcAPriori(A, x0, x1, tol, "jacobi")
    return [xn, xPrev,  n, n2]


def prepareA_Priori(A, x0, x1, opt):
    D = np.diag(np.diag(A))
    L = np.tril(A, -1)
    R = np.triu(A, 1)
    xNorm = np.linalg.norm(x0 - x1, np.inf)
    if (opt == "jacobi"):
        B = np.linalg.inv(D) @ (L + R)
    else:
        B = - np.linalg.inv(D + L) @ R
    bNorm = np.linalg.norm(B, np.inf)
    return [xNorm, bNorm]


def calcDevation(A, xn, xPrev, opt):
    [xNorm, bNorm] = prepareA_Priori(A, xn, xPrev, opt)
    aPostPriori = (bNorm / (1 - bNorm)) * xNorm
    return aPostPriori


def calcAPostPriori(A, x0, x1, opt):
    [xNorm, bNorm] = prepareA_Priori(A, x0, x1, opt)
    aPostPriori = bNorm / (1-bNorm) * np.abs(np.linalg.norm(x1 - x0, np.inf))
    return aPostPriori


def calcAPriori(A, x0, x1, tol, opt):
    [xNorm, bNorm] = prepareA_Priori(A, x0, x1, opt)
    n2 = np.log(tol * (1 - bNorm) / xNorm) / np.log(bNorm)
    return n2


[xn, xPrev, n, n2] = jacobi(A, b, np.zeros(6), 10**(-3))
print("Resulat: ", xn, "\nAnzahl Iterationen: ",
      n, "\nAnzahl Iterationen mit a Priori: ", n2)
xExact = np.linalg.solve(A, b)
print("Abweichung tatsächlich: ", np.linalg.norm(xn - xExact, np.inf))
print("A post Priori: ", calcAPostPriori(A, xn, xPrev, "jacobi"))
