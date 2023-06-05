import numpy as np

a = 0
b = 0.5


def f(x): return np.exp(-x**2)


# 1 Stützstelle = n = 1
G1f = (b-a) * f((a+b)/2)
# 2 Stützstellen = n = 2
Gf2 = (b-a)/2 * (f((-1/np.sqrt(3)) * (b-a)/2 + (b + a) / 2) +
                 f((1/np.sqrt(3)) * (b-a)/2 + (b+a) / 2))
# 3 Stützstellen = n = 3
Gf3 = (b-a)/2 * (5/9 * f((-np.sqrt(0.6)) * (b-a)/2 + (b+a) / 2) + 8/9 *
                 f((b+a)/2)) + (b-a)/2 * (5/9 * f((np.sqrt(0.6)) * (b-a)/2 + (b+a) / 2))

print("G1f = ", G1f)
print("Gf2 = ", Gf2)
print("Gf3 = ", Gf3)
