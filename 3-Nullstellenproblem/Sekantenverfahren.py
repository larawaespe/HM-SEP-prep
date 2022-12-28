import numpy as np


# sekanten Verahren


def f(x):
    return np.exp(x**2)+x**(-3)-10  # Ersetzen


def sekantenVerfahren(x0, x1, iterations):
    for i in range(iterations):
        print("Iteartion: ", i,  "Wert: ", x0)
        temp = x1
        x1 = x1 - ((x1-x0) / (f(x1) - f(x0))) * f(x1)
        x0 = temp


sekantenVerfahren(-1.0, -1.2, 10)
