import numpy as np


def mittelpunkt(f, a, b, n, y0):    
    h = (b-a)/n
    t_mittelpunkt = np.zeros(n+1)
    y_mittelpunkt = np.zeros(n+1)

    t_mittelpunkt[0] = a
    y_mittelpunkt[0] = y0

    for i in range(0, n):
        t_mittelpunkt_half = t_mittelpunkt[i] + h/2
        y_mittelpunkt_half = y_mittelpunkt[i] + h / \
            2 * f(t_mittelpunkt[i], y_mittelpunkt[i])
        t_mittelpunkt[i + 1] = t_mittelpunkt[i] + h
        y_mittelpunkt[i + 1] = y_mittelpunkt[i] + h * \
            f(t_mittelpunkt_half, y_mittelpunkt_half)
    return t_mittelpunkt, y_mittelpunkt

def f_example(x, y):
    return x**2 / y


x, y_mittelpunkt, = mittelpunkt(
    f_example, 0, 1.4, 2, 2)
print("x: ", x)
print("y_mittelpunkt: ", y_mittelpunkt)