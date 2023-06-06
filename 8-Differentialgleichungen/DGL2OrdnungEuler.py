import numpy as np
import matplotlib.pyplot as plt

a = 0.
b = 1.
h = 0.1
n = np.int((b-a)/h)
rows = 4

x = np.zeros(n+1)
z = np.zeros([rows, n+1])

x[0] = a
z[:, 0] = np.array([0., 2., 0., 0.])

print('x= ', x)
print('z= ', z)


def f(x, z): return np.array(
    [z[1], z[2], z[3], np.sin(x)+5-1.1*z[3]+0.1*z[2]+0.3*z[0]])


print(f(x[0], z[:, 0]))

for i in range(0, n):
    x[i+1] = x[i]+h
    z[:, i+1] = z[:, i]+h*f(x[i], z[:, i])

    print(x[i+1])
    print(z[:, i+1])


plt.plot(x, z[0, :], x, z[1, :], x, z[2, :], x, z[3, :])
plt.legend(
    ["Lösung y(x)", "y'(x)", "y''(x)", "y'''(x)"])
plt.grid()
plt.show()
