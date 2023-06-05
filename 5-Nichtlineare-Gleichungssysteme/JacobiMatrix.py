import sympy as sp

x1, x2, x3 = sp.symbols('x1 x2 x3')

f1 = sp.log(x1**2 + x2**2) + x3**2
f2 = sp.exp(x2**2 + x3**2) + x1**2
f3 = 1/(x3**2 + x1**2) + x2**2
print('f1: ', f1)
print('f2: ', f2)
print('f3: ', f3)

f = sp.Matrix([f1, f2, f3])
print('f: ', f)

X = sp.Matrix([x1, x2, x3])
Df = f.jacobian(X)
print('Df: ')
sp.pprint(Df)

# Für x1, x2, x3 einen Wert einsetzen
Df0 = Df.subs([(x1, 1), (x2, 2), (x3, 3)])
print('Df0: ')
sp.pprint(Df0)
print("Df-Auswertung")
sp.pprint(Df0.evalf())
