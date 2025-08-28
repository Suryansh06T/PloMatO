import matplotlib.pyplot as plt


def vline(x0s:list, label="Extrema", color=(.7, .1, .1, .5)):
    ymin, ymax = plt.ylim()
    xmin, xmax = plt.xlim()
    yoffset = 0.01 * (ymax - ymin)
    xoffset = 0.002 * (xmax - xmin)
    for idx, x in enumerate(x0s):
        plt.axvline(x, linestyle='-.', linewidth=1, color=color, marker='')
        if idx%2: plt.text(x+xoffset, ymin+yoffset, f"{x:0.5g}", fontsize=8)
        else: plt.text(x+xoffset, ymax-yoffset*2, f"{x:0.5g}", fontsize=8)
    plt.plot([], [], label=label, marker='', linestyle='-.', linewidth=1, color=color)


if __name__ == "__main__":
    from matplotlib import pyplot as plt
    import numpy as np
    import derivative

    x = np.linspace(-100, 100, 100)
    y = np.cos(x/10)
    x0s, y0s = derivative.maxima_minima(y, x)
    plt.plot(x, y, marker='')
    vline(x0s)
    print(x0s, y0s)
    plt.show()
    
