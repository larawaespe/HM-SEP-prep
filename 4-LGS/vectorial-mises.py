import numpy as np

# Berechnung grösster Eigenwert und dazugehöriger Eigenvektor


def vectorialiteration(A):
    x = np.zeros(A.shape[0])
    eigenwert = 0
    xplus1 = np.eye(A.shape[0], 1)
    while np.linalg.norm(xplus1-x) > 1e-4:
        x = xplus1
        xplus1 = A@x / np.linalg.norm(A@x)
        eigenwert = x.T @ x/x.T@x
    return xplus1, eigenwert


A = np.array([[1, 1, 0], [3, -1, 2], [2, -1, 3]])
v, h = vectorialiteration(A)
print("Grösstereigenwert: ", h)
print("Dazugehöriger Eigenvektor:\n", v)
print("Eigenwerte und Eigenvektoren mit numpy.linalg.eig(A):")
print(np.linalg.eig(A))
