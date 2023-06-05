import sympy as sp

x1, x2, x3 = sp.symbols('x1 x2 x3')

f1 = x1 + x2**2 - x3**2 - 13
f2 = sp.log(x2/4) + sp.exp(0.5 * x3 - 1) - 1
f3 = (x2 - 3)**2 - x3**3 + 7
print('f1: ', f1)
print('f2: ', f2)
print('f3: ', f3)

f = sp.Matrix([f1, f2, f3])
print('f: ', f)

X = sp.Matrix([x1, x2, x3])
Df = f.jacobian(X)
print('Df: ')
sp.pprint(Df)
Df0 = Df.subs([(x1, 1.5), (x2, 3), (x3, 2.5)])
print('Df0: ')
sp.pprint(Df0)

x0 = sp.Matrix([1.5, 3, 2.5])
x = sp.Matrix([x1, x2, x3])
f0 = f.subs([(x1, 1.5), (x2, 3), (x3, 2.5)])
g = f0 + Df0 * (x-x0)
print("g(x1, x2, x3)")
sp.pprint(g.evalf())
