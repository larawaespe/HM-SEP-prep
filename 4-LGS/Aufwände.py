import numpy as np


def print_Aufwaende(n):
    gauss = (2.0/3.0)*n**3 + (5.0/2.0)*n**2 - (13.0/6.0)*n
    lr_zerlegung = (2.0/3.0)*n**3 + (7.0/2.0)*n**2 - (13.0/6.0)*n
    qr_zerlegung = (5.0/3.0)*n**3 + 4.0*n**2 + (7.0/3.0)*n - 7
    print("Gauss-Zerlegung: ", gauss)
    print("LR-Zerlegung:    ", lr_zerlegung)
    print("QR-Zerlegung:    ", qr_zerlegung)
    return [gauss, lr_zerlegung, qr_zerlegung]


[gauss, lr_zerlegung, qr_zerlegung] = print_Aufwaende(1000000)

print("dauer Jahre", gauss / 10**9 / 60 / 60 / 24 / 365)
