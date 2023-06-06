import numpy as np
from matplotlib import pyplot as plt

verbose = True
verboseprint = print if verbose else lambda *a, **k: None

a = 0.
b = 1.
h = 0.1
n = np.int((b-a)/h)
rows = 4

z = np.zeros([rows, n+1])


z[:, 0] = np.array([0., 2., 0., 0.])


def f(x, z): return np.array(
    [z[1], z[2], z[3], np.sin(x)+5-1.1*z[3]+0.1*z[2]+0.3*z[0]])


def mittlepunkt(f, a, b, n, y0, h):
    x = np.zeros(n+1)
    x[0] = a
    y = np.zeros((np.shape(y0)[0], n+1))
    y[:, 0] = y0
    verboseprint("x[0] =", np.round(x[0], 3))
    verboseprint("y[0] =", np.round(y[0][0], 3))
    for i in range(0, n):
        verboseprint("Schritt: ", i)
        xh2 = x[i] + (h/2)
        verboseprint("  xh2 = x["+str(i)+"] + h/2 =", round(xh2, 3))
        yh2 = y[:, i] + (h/2*f(x[i], y[:, i]))
        verboseprint(
            "  yh2 = x["+str(i)+"] (h/2 * f(x["+str(i)+"], y["+str(i)+"])) =", np.round(yh2, 3))
        y[:, i + 1] = y[:, i] + h * f(xh2, yh2)
        verboseprint("  y["+str(i+1)+"] = (y["+str(i) +
                     "] + h * f(xh2, yh2) =", np.round(y[:, i + 1], 3))
        x[i + 1] = x[i] + h
        verboseprint("  x["+str(i+1)+"] = x["+str(i) +
                     "] + h =", np.round(x[i + 1], 3))
        verboseprint("  Z[" + str(i) + "] =", y[:, i+1])
    return [x, y]


[x, y_mittlepunkt] = mittlepunkt(f, a, b, n, z[:, 0], h)
print("Lösung: ", y_mittlepunkt[0, :])


plt.plot(x, y_mittlepunkt[0, :], x, y_mittlepunkt[1, :], x, y_mittlepunkt[2, :], x, y_mittlepunkt[3, :])
plt.legend(
    ["Lösung y(x)", "y'(x)", "y''(x)", "y'''(x)"])
plt.grid()
plt.show()
