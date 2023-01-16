import numpy as np
import pprint
# https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html


# Parameter kann Vektor oder Matrix sein
def print_Normen(A):
    print("1-Norm: ", np.linalg.norm(A, 1))
    print("2-Norm: ", np.linalg.norm(A, 2))
    print("Infinity-Norm: ", np.linalg.norm(A, np.inf))


def print_Konditionszahl(A, norm=np.inf):
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    print("Konditionszahl: ", cond)

# wenn b und b_abweichung Vektoren sind


def abschaetzung_fehlerbehateter_Vektor(A, b, b_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    abs_error = np.linalg.norm(np.linalg.inv(
        A), norm) * np.linalg.norm(b-b_abweichung, norm)
    rel_error = cond * (np.linalg.norm(b-b_abweichung,
                        norm)/np.linalg.norm(b, norm))
    print("Konditionszahl:   ", round(cond, 3))
    print("Absoluter Fehler: ", abs_error)
    print("Relativer Fehler: ", rel_error)
    return [abs_error, rel_error]

# wenn b ein vektor ist und b_abweichung um max e von jeder Komponente abweicht


def abschaetzung_fehlerbehateter_Vektor_komponenten(A, b, b_minus_b_abweichung_norm, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    abs_error = np.linalg.norm(np.linalg.inv(
        A), norm) * b_minus_b_abweichung_norm
    rel_error = cond * b_minus_b_abweichung_norm/np.linalg.norm(b, norm)
    print("Konditionszahl:   ", round(cond, 3))
    print("Absoluter Fehler: ", abs_error)
    print("Relativer Fehler: ", rel_error)
    return [abs_error, rel_error]

# Rechnet beide LGS aus und vergleicht sie


def fehler_tatsächlich_Vektor(A, b, b_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    x_fehler = np.linalg.solve(A, b_abweichung)
    print("tatsächlicher Fehler", np.linalg.norm(
        x_fehler - x, norm) / np.linalg.norm(x, norm))

# Wenn gefragt wird wie gross darf b_abweichung anhand eines fehlers max sein


def abschaetzung_fehlerbehateter_Vektor_max_e(A, b, relativ_fehler_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    abs_error_e = relativ_fehler_abweichung / np.linalg.norm(np.linalg.inv(
        A), norm)
    rel_error_e = relativ_fehler_abweichung / cond
    print("Konditionszahl:   ", round(cond, 3))
    print("Absoluter Fehler e: ", abs_error_e)
    print("Relativer Fehler e: ", rel_error_e)
    return [abs_error_e, rel_error_e]

# wenn b und b_abweichung Vektoren sind und A und A_abweichung Matrizen sind


def abschaetzung_fehlerbehatete_Matrix_und_Vektor(A, A_abweichung, b, b_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    pre_condition = cond * \
        (np.linalg.norm(A-A_abweichung, norm)/np.linalg.norm(A, norm))
    if (pre_condition >= 1):
        print("ERROR: Preconditions not met!")
    else:
        rel_error = cond/(1-cond * (np.linalg.norm(A-A_abweichung, norm)/np.linalg.norm(A, norm)))*(np.linalg.norm(A -
                                                                                                                   A_abweichung, norm)/np.linalg.norm(A, norm)+np.linalg.norm(b-b_abweichung, norm)/np.linalg.norm(b, norm))
        print("Vorbedingung:     ", round(pre_condition, 3))
        print("Relativer Fehler: ", round(rel_error, 3))
        return rel_error

# wenn b und b_abweichung Vektoren sind und A und A_abweichung Matrizen sind und b_abweichung, A_abweichung um max e von jeder Komponente abweichen


def abschaetzung_fehlerbehatete_Matrix_und_Vektor_komponenten(A, A_minus_A_abweichung_norm, b,  b_minus_b_abweichung_norm, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    pre_condition = cond * \
        A_minus_A_abweichung_norm/np.linalg.norm(A, norm)
    if (pre_condition >= 1):
        print("ERROR: Preconditions not met!")
    else:
        rel_error = cond/(1-cond * A_minus_A_abweichung_norm/np.linalg.norm(A, norm))*(A_minus_A_abweichung_norm /
                                                                                       np.linalg.norm(A, norm)+b_minus_b_abweichung_norm/np.linalg.norm(b, norm))
        print("Vorbedingung:     ", round(pre_condition, 3))
        print("Relativer Fehler: ", rel_error)
        return rel_error

# Wenn gefragt wird wie gross darf b_abweichung anhand eines fehlers max sein und A auch Fehler hat


def abschaetzung_fehlerbehatete_Matrix_und_Vektor_max_e(A, A_abweichung_ganz, b, relativ_fehler_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    pre_condition = cond * A_abweichung_ganz
    if (pre_condition >= 1):
        print("ERROR: Preconditions not met!")
    else:
        rel_error_e = relativ_fehler_abweichung / \
            (cond/(1-cond * (A_abweichung_ganz/np.linalg.norm(A, norm)))) - \
            (A_abweichung_ganz/np.linalg.norm(A, norm))
        print("Vorbedingung:     ", round(pre_condition, 3))
        print("Relativer Fehler e: ", rel_error_e)
        return rel_error_e


""" b = np.array([[4], [6]])
bDev = np.array([[4], [6 + 0.2]])
A = np.array([[2, 1], [4, 3]]) """

A = np.array([[-4, 20, 35, 5],
              [-4, -30, -15, 55],
              [-8, 40, -80, -65],
              [23, -15, 30, 15]], dtype=np.float64)
A = np.array([[1, 0, 2], [0, 1, 0], [10**-4, 0, 10**-4]],
             dtype=np.float64)  # Ersetzen
#A = np.array([[2, 4], [4, 8.1]], dtype=np.float64)


b = np.array([[1], [10], [8], [40]], dtype=np.float64)
b = np.array([[1], [1], [0]], dtype=np.float64)
# b = np.array([[1], [1.5]], dtype=np.float64)  # Ersetzen
bf = np.array([[1], [1], [1.6665833374997917e-07]],
              dtype=np.float64)  # Ersetzen
b_minsus_b_abweichung_norm = 0.1  # Ersetzen
A_minsus_A_abweichung_norm = 1e-7  # Ersetzen
A_minsus_A_abweichung_norm = A_minsus_A_abweichung_norm * \
    3  # Abweichung mal Spalten oder Zeilen rechnen
print_Normen(b)
print_Normen(A)
print_Konditionszahl(A)

# A,b aus LGS, Gestörte Matrix b, Norm zur Berechnung (default infinity norm)
# Der Abs und Rel Fehler beziehen sich auf den Lösungsvektor x

# abschaetzung_fehlerbehateter_Vektor_komponenten(
#   A, b, b_minsus_b_abweichung_norm, np.inf)
# abschaetzung_fehlerbehatete_Matrix_und_Vektor_komponenten(
#   A, A_minsus_A_abweichung_norm, b, b_minsus_b_abweichung_norm, np.inf)
#abschaetzung_fehlerbehateter_Vektor_max_e(A, b, 0.01, np.inf)

#[abs_error, rel_error] = abschaetzung_fehlerbehateter_Vektor(A, b, bf, np.inf)
#fehler_tatsächlich_Vektor(A, b, bf, np.inf)
abschaetzung_fehlerbehatete_Matrix_und_Vektor_max_e(
    A, A_minsus_A_abweichung_norm, b, 0.01, np.inf)


# rel_error_with_err_matrix = abschaetzung_fehlerbehatete_Matrix_und_Vektor(
#    A, A, b, b, np.inf)
