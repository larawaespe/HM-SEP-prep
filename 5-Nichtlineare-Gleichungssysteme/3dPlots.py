import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D


def plot(X, Y, Z, xLabel, yLabel, zLabel, title):
    grid(X, Y, Z, xLabel, yLabel, zLabel, title)
    surface(X, Y, Z, xLabel, yLabel, zLabel, title)
    hoehenlinien(X, Y, Z, xLabel, yLabel, title)


def grid(X, Y, Z, xLabel, yLabel, zLabel, title):
    fig = plt.figure(0)
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_wireframe(X, Y, Z, rstride=10, cstride=10)

    plt.title(title)
    ax.set_xlabel(xLabel)
    ax.set_ylabel(yLabel)
    ax.set_zlabel(zLabel)
    plt.show()


def surface(X, Y, Z, xLabel, yLabel, zLabel, title):
    fig = plt.figure(1)
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X, Y, Z, cmap=cm.coolwarm,
                           linewidth=0, antialiased=False)
    fig.colorbar(surf, shrink=0.5, aspect=5)

    plt.title(title)
    ax.set_xlabel(xLabel)
    ax.set_ylabel(yLabel)
    ax.set_zlabel(zLabel)
    plt.show()


def hoehenlinien(X, Y, Z, xLabel, yLabel, title):
    fig = plt.figure(0)
    cont = plt.contour(X, Y, Z, cmap=cm.coolwarm)
    fig.colorbar(cont, shrink=0.5, aspect=5)

    plt.title(title)
    plt.xlabel(xLabel)
    plt.ylabel(yLabel)
    plt.show()


g = 9.81
[v, a] = np.meshgrid(np.linspace(0, 100, 100), np.linspace(0, np.pi/2, 100))
w = v**2*np.sin(2*a)/g
plot(v, a, w, 'Geschwindigkeit v0 [m/s]',
     'Startwinkel alpha [rd]', 'Wurfseite W [m]', 'Wurfseite')

R = 8.31
[V, T] = np.meshgrid(np.linspace(0.02, 0.2, 99), np.linspace(0, 100000, 100))
p = R*T/V
plot(V, T, p, 'Volumen V [m3]', 'Temperatur T [K]',
     'Druck p=RT/V [N/m2]', 'p(T,V)')

R = 8.31
[p, t] = np.meshgrid(np.linspace(0.02, 0.2, 99), np.linspace(0, 100000, 100))
V = R*T/p
plot(p, T, V, 'Druck p[N/m2]', 'Temperatur T [K]',
     'Volumen V=RT/p [m3]', 'V(p,t)')


R = 8.31
[p, V] = np.meshgrid(np.linspace(1e4, 1e5, 100), np.linspace(0, 10, 100))
T = p*V/R
plot(p, V, T, 'Druck p[N/m2]', 'Volumen V [m3]',
     'Temperatur V=pV/R [K]', 'T(p,V)')
