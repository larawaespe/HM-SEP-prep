import matplotlib.pyplot as plt
import numpy as np

verbose = True
verboseprint = print if verbose else lambda *a, **k: None


def SplineInterpolation(x, y, xx):
    a = y[:-1]  # Task 1
    verboseprint("1. Task\n  a: ", a)
    h = x[1:] - x[:-1]  # Task 2
    verboseprint("\n2. Task\n  h: ", h)
    c = np.zeros(len(x))  # Task 3
    verboseprint("\n3. Task\n  c: ", c)
    # Task 4.
    A = 2 * np.diag(h[:-1] + h[1:]) + \
        np.diag(h[1:-1], -1) + np.diag(h[1:-1], 1)
    z = 3 * (y[2:] - y[1:-1]) / h[1:] - 3 * (y[1:-1] - y[:-2]) / h[:-1]
    c[1:-1] = np.linalg.solve(A, z)
    verboseprint("\n4. Task\n  Geleichungsystem\n  A:\n", A)
    verboseprint("z: ", z)
    verboseprint("Lösung LGS:", c[1:-1])
    verboseprint("c: ", c)

    # Task 5
    b = ((y[1:] - y[:-1]) / h) - (h / 3) * (c[1:] + 2*c[:-1])
    verboseprint("\n5. Task\n  b: ", b)

    # Task 6
    d = (1 / (3 * h)) * (c[1:] - c[:-1])
    verboseprint("\n6. Task\n  d: ", d)

    yy = np.zeros(xx.size)
    for i in range(0, x.size - 1):
        iOfXValues, = np.nonzero((xx >= x[i]) & (xx <= x[i + 1]))
        dx = xx[iOfXValues] - x[i]
        if iOfXValues.size > 0:
            yy[iOfXValues] = a[i] + b[i] * dx + c[i] * dx ** 2 + d[i] * dx ** 3
    return yy


x = np.array([0, 2, 6], dtype=np.float64)
y = np.array([0.1, 0.9, 0.1], dtype=np.float64)
xx1 = np.arange(0, 2.1, 0.1)  # X values for new Spline Function
xx2 = np.arange(2, 6, 0.1)  # X values for new Spline Function


yy1 = SplineInterpolation(x, y, xx1)
yy2 = SplineInterpolation(x, y, xx2)
plt.plot(xx1, yy1,  color="red")
plt.plot(xx2, yy2,  color="blue")
plt.title('Spline Funktion')
plt.show()
print("\nY Values:", y)
print("Lösung: ", np.concatenate((yy1, yy2)))
