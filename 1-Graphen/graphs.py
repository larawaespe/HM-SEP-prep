import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(1.99, 2.01, 501)
f1 = x**7 - 14*x**6 + 84*x**5 - 280*x**4 + 560*x**3 - 672*x**2 + 448*x - 128
f2 = (x-2)**7

plt.plot(x, f1, x, f2)
plt.xlim([1.99, 2.01])
#plt.ylim([0, 5])
plt.legend(['f1', 'f2'])
plt.xlabel("x-Label")
plt.ylabel("y-Label")
plt.title("Title")
plt.grid()
plt.show()

x2 = np.arange(1.0, 10.0, 0.5)
f3 = x2**2
plt.plot(x2, f3, label="f3")
plt.legend()
plt.grid()
plt.show()
