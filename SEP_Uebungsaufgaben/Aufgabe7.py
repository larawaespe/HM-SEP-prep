import numpy as np
import matplotlib.pyplot as plt


def euler(f, a, b, h, y0):
    # euler verfahren
    n = int((b-a)/h)

    t_euler = np.zeros(n+1)
    y_euler = np.zeros(n+1)

    t_euler[0] = a
    y_euler[0] = y0

    for i in range(0, n):
        t_euler[i + 1] = t_euler[i] + h
        y_euler[i + 1] = y_euler[i] + h * f(t_euler[i], y_euler[i])
    return t_euler, y_euler


def rungeKutta(f, a, b, h, y0):
    n = int((b-a)/h)
    t = np.zeros(n+1)
    y = np.zeros(n+1)

    t[0] = a
    y[0] = y0

    for i in range(0, n):
        k1 = f(t[i], y[i])
        k2 = f(t[i] + h/2, y[i] + h/2 * k1)
        k3 = f(t[i] + h/2, y[i] + h/2 * k2)
        k4 = f(t[i] + h, y[i] + h * k3)
        t[i + 1] = t[i] + h
        y[i + 1] = y[i] + \
            h * 1/6 * (k1 + 2*k2 + 2*k3 + k4)
    return t, y


def f_example(x, y):
    return 0.1 * y + np.sin(2 * x)


y0 = 0
a = 0
b = 6
x, y_euler, = euler(f_example, a, b, 0.2, y0)
x, y_rungeKutta = rungeKutta(f_example, a, b, 0.2, y0)
print("x: ", x)

plt.plot(x, y_euler, label="euler")
plt.plot(x, y_rungeKutta, label="runge Kutta")
plt.legend()
plt.grid()
plt.show()

# b)
plt.semilogy(x, np.abs(y_euler-y_rungeKutta))
plt.grid()
plt.show()
