import sympy as sp

a, b, c, d, x = sp.symbols('a b c d x')
s0 = a + 2*x + c*x**2 + 0.5*x**3
s1 = 6 + b*(x-2) + 2 * (x-2)**2 + d*(x-2)**3

xwert = 2

# not-a-knot condition (s0'''(xübergang) = s1'''(xübergang))
sdiff = sp.diff(s0, x, 3)
sdiff2 = sp.diff(s1, x, 3)
print("Ableitung von s0: " + str(sdiff))
print("Ableitung von s1: " + str(sdiff2))
print( sp.solve([sdiff.subs(x, xwert) - sdiff2.subs(x, xwert)], [a, b, c, d]))
print()


# gleiche Krümmung (s0''(xübergang) = s0''(xübergang))
sdiff = sp.diff(s0, x, 2)
sdiff2 = sp.diff(s1, x, 2)
print("Ableitung von s0: " + str(sdiff))
print("Ableitung von s1: " + str(sdiff2))
print(sp.solve([sdiff.subs(x, xwert) - sdiff2.subs(x, xwert)], [a, b, c]))

print()

# keine Knicke (s0'(xübergang) = s0'(xübergang))
sdiff = sp.diff(s0, x, 1)
sdiff2 = sp.diff(s1, x, 1)
print("Ableitung von s0: " + str(sdiff))
print("Ableitung von s1: " + str(sdiff2))
print(sp.solve([sdiff.subs(x, xwert) - sdiff2.subs(x, xwert)], [a, b]))
print()

# stetischer Übergang (s0(xübergang) = s0(xübergang))
print(sp.solve([s0.subs(x, xwert) - s1.subs(x, xwert)], [a, b, c, d]))
