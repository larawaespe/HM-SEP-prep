import numpy as np


def eps(basis, stellenMantisse):
    print("Maximaler Fehler, durch Rundung EPS: ", basis/2*basis**(-2))


eps(100, 2)
