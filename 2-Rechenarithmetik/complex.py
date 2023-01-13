import numpy as np

# normalform
z = 3 - 11j
z = (1-np.sqrt(2)*1j)**3
print(z)
print(z.real)
print(z.imag)
# komplexe zahl umwandeln in trigometrische form
angle = np.angle(z)
if np.angle(z) < 0:
    angle = np.angle(z) + 2*np.pi
    #print(np.angle(z, deg=True))
print(angle)
print("absolutwert: ", np.abs(z))

# komplexe zahl in trigometrische form umwandeln
print("\ntrigometrische form")
print(np.abs(z) * (np.cos(np.angle(z)) + 1j * np.sin(np.angle(z))))
print(f"{np.abs(z)}*(cos({angle})+j*sin({angle}))")

# komplexe zahl in exponential form umwandeln
print("exponential form")
print(f"{np.abs(z)}*e^j*{angle}")

print(z.conjugate())
# für trigometrische form und exponential form vorzeichen von j umwandeln
print("trigometrische form und exponential form von konjungierter komplexer zahl")
print(f"{np.abs(z)}*(cos({angle})-j*sin({angle}))")
print(f"{np.abs(z)}*e^-j*{angle}")

# degree in radiant
print("\ncalculate complex number")
deg = -40*2*np.pi/360
deg2 = 30*2*np.pi/360
print(4*(np.cos(deg)+1j*np.sin(deg)) +
      2*np.exp(1j*deg2) - 3 + 1.5j)

print((1-np.sqrt(2)*1j)**3)
z = (1-np.sqrt(2)*1j)**3
