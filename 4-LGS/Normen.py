import numpy as np

A = np.array([[4, 2, -3], [1, -4, 0], [-3, -5, 2]], dtype=np.float64)
A = np.array([[4, -5], [-3, 5]])
A = np.array([[1, 1], [3, 4]])

b = np.array([4, 1, -8], dtype=np.float64)


def norm1Matrix(X):
    sumOfRows = []
    for i in range(0, X.shape[0]):
        sumOfRows.append(sum(map(abs, (X[:, i]))))
    return sumOfRows[np.argmax(sumOfRows, axis=0)]


def normEndlessMatrix(X):
    sumOfRows = []
    for i in range(0, X.shape[0]):
        sumOfRows.append(sum(map(abs, (X[i]))))
    return sumOfRows[np.argmax(sumOfRows, axis=0)]


def norm1Vector(x):
    return sum(map(abs, (x)))


def norm2Vector(x):
    return np.sqrt(np.sum(np.power(x, 2)))


def normEndlessVector(x):
    return abs(x[np.argmax(abs(x), axis=0)])


print("1 Norm Matrix: ",  np.linalg.norm(A, 1))
print("1 Norm Matrix: ", norm1Matrix(A))
print("Endless Norm Matrix: ", np.linalg.norm(A, np.inf))
print("Endless Norm Matrix: ", normEndlessMatrix(A))
print("2 Norm Matrix: ", np.linalg.norm(A))
print("Norm 1 vector: ", np.linalg.norm(b, 1))
print("Norm 1 vector: ", norm1Vector(b))
print("Norm 2 vector: ", np.linalg.norm(b))
print("Norm 2 vector: ", norm2Vector(b))
print("Norm Endless vector: ",  np.linalg.norm(b, np.inf))
print("Norm Endless vector: ", normEndlessVector(b))
