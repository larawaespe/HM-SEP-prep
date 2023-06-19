import numpy as np
import sympy as sp
import matplotlib.pyplot as plt


verbose = True  # Set to True to see the calculation steps
verboseprint = print if verbose else lambda *a, **k: None


t = sp.Symbol("t")
f = 2*sp.exp(-(t/10-2)**4)
absoluteValue = sp.integrate(f, (t, 20, 5)).evalf()
print("Integierte Wert: ", absoluteValue)


def f(t):
    return 2*np.exp(-(t/10-2)**4)


def hj_calc(a, b, j):
    return (b-a)/2**j


def romberg(f, a, b, m):
    T = np.zeros((m+1, m+1))
    for j in range(0, m+1):
        hj = hj_calc(a, b, j)
        n = 2**j
        summe = 0
        for i in range(1, n):
            xi = a + i*hj
            summe += f(xi)

        T[j, 0] = hj * ((f(a) + f(b))/2 + summe)
        verboseprint("T", str(j) + "0 = ", T[j, 0], "= h" + str(j) +
                     "*( (f(a) + f(b)) / 2 + sum(f(xi)) i = 1 bis " + str(n-1) + "")
        verboseprint("  n", str(j) + " = 2**" + str(j) + " = ", n)
        verboseprint("  h", str(j) + " =  (b - a) / " + str(n) + " = ", hj)

    for k in range(1, m+1):
        verboseprint("Tj", k)
        for j in range(0, m-k+1):
            T[j, k] = (4**k * T[j+1, k-1] - T[j, k-1]) / (4**k - 1)
            verboseprint("  T", str(j)+str(k), "=", str(4**k)+"T" +
                         str(j+1)+str(k-1)+"-T"+str(j)+str(k-1)+"/"+str(4**k-1), "=", str(T[j, k]))

    print(T)
    return T[0, m]


a = 0
b = 40
integral = romberg(f, a, b, 3)
print('Lösung: ', integral)
