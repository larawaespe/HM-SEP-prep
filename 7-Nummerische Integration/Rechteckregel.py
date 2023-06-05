import numpy as np


def f(x):
    return np.sin(x)


def RF(a, b, f):  # a unten b oben
    result = f((a+b)/2)*(b-a)
    print("f((a+b)/2)*(b-a)")
    print("Resulat:", result)


a = 0
b = np.pi
RF(a, b, f)
