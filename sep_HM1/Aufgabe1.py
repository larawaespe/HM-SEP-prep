import numpy as np


def p(x): return 48*x**2+16*x-12
def pDev(x): return 96*x+16


print(p(1.46))
# absolut
print(np.abs((0.114*10**3)-p(1.46)))
# relativ
print(np.abs((0.114*10**3)-p(1.46))/p(1.46))


def pHorn(x): return (48*x+16)*x-12
def pHornDev(x): return 48*x+16


print(pHorn(1.46))
# absolut
print(np.abs((0.114*10**3)-pHorn(1.46)))
# relativ
print(np.abs((0.114*10**3)-pHorn(1.46))/pHorn(1.46))
