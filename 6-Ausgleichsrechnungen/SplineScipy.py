import matplotlib.pyplot as plt
import numpy as np
import scipy.interpolate as interpolate

xx = np.arange(1900, 2015, 5, dtype=np.float64)
x = np.array([1900, 1910, 1920, 1930, 1940, 1950, 1960, 1970,
             1980, 1990, 2000, 2010],  dtype=np.float64)
y = np.array([75.995, 91.972, 105.711, 123.203, 131.669, 150.697, 179.323,
             203.212, 226.505, 249.633, 281.422, 308.745], dtype=np.float64)

cs = interpolate.CubicSpline(x, y)
plt.plot(x, y, label='original')
plt.plot(xx, cs(xx), label='interpolate cubicSpline')


x = np.arange(0, 120, 10)
xxPolyVal = np.arange(0, 115, 5)
koef = np.polyfit(x, y, x.size - 1)
plt.plot(xx, np.polyval(koef, xxPolyVal), label='polyval')

plt.title("Scipy Interpolate")
plt.legend()
plt.show()
