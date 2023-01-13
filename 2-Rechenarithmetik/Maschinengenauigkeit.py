import numpy as np


def eps(basis, stellenMantisse):
    print("Maximaler Fehler, durch Rundung EPS: ",
          basis/2*basis**(-stellenMantisse))


eps(10, 16)
eps(16, 2)


def qmax(basis, stellenMantisse, emax):
    print("Maximaler Wert QMAX: (1-B**-n)*B**emax = ", (1-basis **
          (-stellenMantisse))*basis**emax)


qmax(2, 5, 7)


def qmin(basis, stellenMantisse, emin):
    print("Minimaler Wert QMIN: B**(emin-1) = ", basis**(emin-1))


qmin(2, 5, -7)

# evtl nur für Dual/binär syystem möglich


def anzVersEps(basis, stellenm, mvorz, stellene):
    print("Anz verschiederener EPS:",
          (basis**(stellenm-1+mvorz))*(basis**(stellene+1)-1)+1)


anzVersEps(2, 15, 1, 5)
