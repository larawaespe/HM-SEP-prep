import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as integrate


def plotDlg(f, xmin, xmax, ymin, ymax, hx, hy):
    y0 = [0]
    [X, Y] = np.meshgrid(np.arange(xmin, xmax, hx), np.arange(ymin, ymax, hy))
    Ydiff = f(X, Y)
    Xdiff = np.ones_like(X)
    # Normate the to one
    norm = np.sqrt(Ydiff**2 + Xdiff**2)
    # Plot arrows
    plt.quiver(X, Y, Xdiff/norm, Ydiff/norm, color='b')
    ti = -1.5
    tf = -2
    res = integrate.solve_ivp(f, [ti, tf], y0, method='RK45', max_step=0.1)
    # Plot red lines --> Anfangswert probelm
    plt.plot(res.t, res.y[0, :], '-r')
    plt.show()


def fuc(x, y):
    return x-y


plotDlg(fuc, -5, 5, -3, 3, 0.5, 0.5)
