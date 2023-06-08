import numpy as np
import matplotlib.pyplot as plt
import sympy as sy

year = np.array([1981, 1984, 1989, 1993, 1997, 2000, 2001, 2003, 2004, 2010])
computerPerHome = np.array(
    [0.5, 8.2, 15, 22.9, 36.6, 51, 56.3, 61.8, 65, 76.7])

# Task a
# Alle Punkte treffen das Polynom
coefficient = np.polyfit(year, computerPerHome, len(year))

x = np.arange(1975, 2020, 0.1)
polyfitValue = []
for value in x:
    polyfitValue.append(np.polyval(coefficient, value))

plt.plot(x, polyfitValue)
plt.plot(year, computerPerHome, ".", color="red", label="data")
plt.ylim([-100, 250])
plt.xlim([1970, 2030])
plt.show()
