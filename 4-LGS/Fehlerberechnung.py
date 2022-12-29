import numpy as np
import pprint
# https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html


# Parameter kann Vektor oder Matrix sein
def print_Normen(A):
    print("1-Norm: ", np.linalg.norm(A, 1))
    print("2-Norm: ", np.linalg.norm(A, 2))
    print("Infinity-Norm: ", np.linalg.norm(A, np.inf))


def abschaetzung_fehlerbehateter_Vektor(A, b, b_abweichung, norm=np.inf):
    # Solve LGS
    x = np.linalg.solve(A, b)
    cond = np.linalg.norm(A, norm) * np.linalg.norm(np.linalg.inv(A), norm)
    abs_error = np.linalg.norm(np.linalg.inv(
        A), norm) * np.linalg.norm(b-b_abweichung, norm)
    rel_error = cond * (np.linalg.norm(b-b_abweichung,
                        norm)/np.linalg.norm(b, norm))
    print("Konditionszahl:   ", round(cond, 3))
    print("Absoluter Fehler: ", round(abs_error, 3))
    print("Relativer Fehler: ", round(rel_error, 3))
    return [abs_error, rel_error]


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


""" b = np.array([[4], [6]])
bDev = np.array([[4], [6 + 0.2]])
A = np.array([[2, 1], [4, 3]]) """

A = np.array([[-4, 20, 35, 5],
              [-4, -30, -15, 55],
              [-8, 40, -80, -65],
              [23, -15, 30, 15]], dtype=np.float64)


b = np.array([[1], [10], [8], [40]], dtype=np.float64)

print_Normen(b)
print_Normen(A)

# A,b aus LGS, Gestörte Matrix b, Norm zur Berechnung (default infinity norm)
# Der Abs und Rel Fehler beziehen sich auf den Lösungsvektor x
#[abs_error, rel_error] = abschaetzung_fehlerbehateter_Vektor(A, b, b, np.inf)


rel_error_with_err_matrix = abschaetzung_fehlerbehatete_Matrix_und_Vektor(
    A, A, b, b, np.inf)
