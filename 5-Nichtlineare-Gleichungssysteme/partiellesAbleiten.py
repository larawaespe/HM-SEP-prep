import sympy as sp

x, t, c = sp.symbols('x,t,c', real=True)
f = sp.sin(x + c*t)

# partielles ableiten
print(sp.diff(f, t))
# zwei faches partielles ableiten
print(sp.diff(sp.diff(f, t), t))