
import numpy as np

# andere Basis umwandeln zu Dezimal


def umwandeln(m, b, e):
    result = 0
    for number in m:
        e -= 1
        result += int(number)*b**e
    print("Konvetiere Zahl", result)
    print("e", e)


# e = 0 -> 0.m
# e = 1 -> m.m
# e = -1 -> 0.0m
umwandeln("1876", 50, 2)
umwandeln("111", 2, 3)
umwandeln("0111", 2, 4)
umwandeln("111", 2, 1)
# 0.0111
umwandeln("111", 2, -1)
