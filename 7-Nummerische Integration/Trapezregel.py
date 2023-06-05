import numpy as np


def f(x):
    return np.sin(x)


def TF(a, b, f):  # a unten b oben
    result = ((f(a) + f(b))/2)*(b-a)
    print("(f(a) + f(b))/2)*(b-a)")
    print("Resulat:", np.round(result, 3))


a = 0
b = np.pi
TF(a, b, f)
