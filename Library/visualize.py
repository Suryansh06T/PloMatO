import matplotlib.pyplot as plt
from Library import fitting, error, derivative, writeback
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
ipl_factor = 20


def vline(x0s:list, label="", color=(.7, .1, .1, .5)):
    ymin, ymax = plt.ylim()
    xmin, xmax = plt.xlim()
    yoffset = 0.01 * (ymax - ymin)
    xoffset = 0.002 * (xmax - xmin)
    for idx, x in enumerate(x0s):
        plt.axvline(x, linestyle='-.', linewidth=1, color=color, marker='')
        if idx%2: plt.text(x+xoffset, ymin+yoffset, f"{x:0.5g}", fontsize=8)
        else: plt.text(x+xoffset, ymax-yoffset*2, f"{x:0.5g}", fontsize=8)
    plt.plot([], [], label=label, marker='', linestyle='-.', linewidth=1, color=color)

def curvefit(X, Y, curve, guess, label, color=(.70, .15, .15, .85)):
    X_fit = np.linspace(np.min(X), np.max(X), len(X)*ipl_factor) 
    fitfn, vars, pout, perr = fitting.curvefit(X, Y, curve, guess)
    legendstr = f"Curve Fitting for {label}\n$\\hookrightarrow$ " + \
        "\n$\\hookrightarrow$".join([var + " = " + error.nist_format(val, err) for var, val, err in zip(vars, pout, perr)])
    plt.plot(X_fit, fitfn(X_fit), label=legendstr, marker='', color=color, linestyle="-")

def extrema(X, Y, label, color):
    x0s, _ = derivative.maxima_minima(X, Y)
    vline(x0s, label=f"Extrema for {label}", color=color)


if __name__ == "__main__":
    from matplotlib import pyplot as plt
    import derivative

    x = np.linspace(-100, 100, 100)
    y = np.cos(x/10)
    x0s, y0s = derivative.maxima_minima(y, x)
    plt.plot(x, y, marker='')
    vline(x0s)
    print(x0s, y0s)
    plt.show()
    
