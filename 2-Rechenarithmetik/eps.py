import numpy as np
import math

# Gibt die Maschinengenaugikeit zurück


def get_eps():
    eps = 1.0
    while 1.0 + eps != 1.0:
        eps_prev = eps
        eps = eps/2.0
    return eps_prev

# Gibt die Anzahl Nachkommastellen zur entsprechenden Basis und eps aus


def get_n_from_B_and_eps(eps, B):
    return 1-(np.log(2*eps)/np.log(B))

# Gibt die grösstmögliche Zahl aus


def get_qmax():
    qmax = 1.0
    while qmax + 1.0 != qmax:
        qmax = qmax * 2

    return qmax


# Bestimme die Maschinengenauigkeit
print("Calculated eps: ", get_eps())
print("Given eps by the system: ", np.finfo(float).eps)

# Bestimme die Stellenzahl bei gegebener Basis
print("Stellenzahl Dezimalsystem: ", get_n_from_B_and_eps(get_eps(), 10))
print("Stellenzahl Dualsystem: ", get_n_from_B_and_eps(
    get_eps(), 2), " plus 1 (Vorzeichen) -> ", get_n_from_B_and_eps(get_eps(), 2)+1)

# Gröstmögliche Zahl qmax
print(get_qmax())
