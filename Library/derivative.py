import numpy as np


def maxima_minima(x, y):
    dy_by_dx = np.gradient(y, x)
    sign_inversion_index = np.where(np.diff(np.sign(dy_by_dx)) != 0)[0]
    x0s, y0s = [], []
    for idx in sign_inversion_index:
        x0, x1 = x[idx], x[idx+1]          # x-values around the zero-crossing
        y0, y1 = dy_by_dx[idx], dy_by_dx[idx+1]  # derivative values at those points
        x_d0 = x0 - y0 * (x1 - x0) / (y1 - y0)
        x0s.append(float(x_d0))
        y0s.append(float(np.interp(x_d0, x, y)))
    return x0s, y0s


if __name__ == "__main__":
    from matplotlib import pyplot as plt
    x = np.linspace(-100, 100, 100)
    y = (x+10)**4
    x0s, y0s = maxima_minima(y, x)
    plt.plot(x, y, marker='')
    for x in x0s: plt.axvline(x)
    print(x0s, y0s)
    plt.show()
    
