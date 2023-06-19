import numpy as np
import matplotlib.pyplot as plt

# Berechnung grösster Eigenwert und dazugehöriger Eigenvektor


def vectorialiteration(A):
    x = np.zeros(A.shape[0])
    eigenwert = 0
    xplus1 = np.array([1, 1, 1])
    # error = np.zeros([40, 1]) falls abs error
    # xplus1 = np.array([[1], [0]]) # startwert
    while np.linalg.norm(xplus1-x) > 1e-15:
        # for i in range(0, 40):  # switch to loop
        x = xplus1
        xplus1 = A@x / np.linalg.norm(A@x)
        eigenwert = x.T @ A @ x/(x.T@x)
        # error[i] = np.abs(1-D[0, 0]) falls abs error
    # plt.semilogy(error)
    # plt.grid()
    # plt.show()
    return xplus1, eigenwert


A = np.array([[3, 0, 0], [1, 3, 0], [0, 0, 6]])
# D = np.array([[3, 0], [0, 1]])  # Eigenwerte für Fehler berechnung
v, h = vectorialiteration(A)
print("Grösstereigenwert: ", h)
print("Dazugehöriger Eigenvektor:\n", v)
print("Eigenwerte und Eigenvektoren mit numpy.linalg.eig(A):")
print(np.linalg.eig(A))
