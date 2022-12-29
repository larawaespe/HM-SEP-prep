
import numpy as np

A = np.array([[8, 5, 2],
              [5, 9, 1],
              [4, 2, 7]], dtype=np.float64)
b = np.array([19, 5, 34], dtype=np.float64)
x = np.array([1, -1, 3], dtype=np.float64)

A = np.array([[3, 2], [1, 4]], dtype=np.float64)
b = np.array([[36], [24]], dtype=np.float64)
x = np.zeros(len(A))


# IMPORTANT somethind is wrong here do use GausSeidelMatrix!!!!
def gausSeidel(A, b, x0, tol):
    x1 = np.copy(x0)
    xn = np.copy(x0)
    xSave = np.copy(x0)
    xPrev = np.copy(x0)
    n = 0
    n2 = 0
    dimension = A.shape[0]
    # while (calcDevation(A, xn, xPrev, "") > tol or n == 0):
    for i in range(11):  # switch to loop
        xPrev = np.copy(xn)
        for j in range(0, dimension):
            d = b[j]
            for i in range(0, dimension):
                if (j != i):
                    d -= A[j][i] * xSave[i]
            xn[j] = d / A[j][j]
            xSave = np.copy(xn)
        print("Iteration : ", n, " res : ", xn)
        if (n == 0):
            x1 = np.copy(xn)

        n += 1
    n2 = calcAPriori(A, x0, x1, tol, "")
    return [xn, xPrev, n, n2]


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


[xn, xPrev, n, n2] = gausSeidel(A, b, x, 10**(-1))
print("Resulat: ", xn, "\nAnzahl Iterationen: ",
      n, "\nAnzahl Iterationen mit a Priori: ", n2)
xExact = np.linalg.solve(A, b)
print("Abweichung tatsächlich: ", np.linalg.norm(xn - xExact, np.inf))
print("A post Priori: ", calcAPostPriori(A, xn, xPrev, "gausSeidel"))
