import numpy as np


def qrVerfahren(A, k):
    Ai = A
    P = np.eye(A.shape[0])
    for i in range(k):
        Q, R = np.linalg.qr(Ai)
        Ai = R@Q
        P = P@Q

    return Ai, P


A = np.array([[1, -2, 0], [2, 0, 1], [0, -2, 1]])
Ai, P = qrVerfahren(A, 100)
print('A')
print(Ai)
print('P')
print(P)
if np.linalg.norm(P.T - np.linalg.inv(P), np.inf) < 1e-10:
    print('P ist ortogonal')

AEig = np.linalg.eig(A)
print('A eigenwerte')
print(AEig[0])
print('A eigenvektoren')
print(AEig[1])
