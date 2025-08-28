from Library import fitting, derivative, visual, error
import matplotlib.pyplot as plt
from pathlib import Path
from sys import platform
import pandas as pd
import numpy as np
import subprocess
import logging


# Set paths
root_filepath = Path(__file__).parent
data_fpath = root_filepath / Path("plot.odf")
stylesheet_fpath = root_filepath / Path("Assets") / Path("origin.mplstyle")
output_fpath = root_filepath / Path("Assets") / Path("output.png")


# Fetch data
plt.style.use(stylesheet_fpath)
dataframe = pd.read_excel(data_fpath, header=[0, 1, 2, 3])
logging.basicConfig(level=logging.INFO)


# Populate input variables
columns = dataframe.columns
X, Y1, Y2 = dataframe.X.iloc[:, 0], dataframe.Y1.iloc[:, 0], dataframe.Y2.iloc[:, 0]
Y1E, Y2E = dataframe.Y1E.iloc[:, 0], dataframe.Y2E.iloc[:, 0]
_, X_name, X_unit, X_comment = columns[:][1]
_, Y1_name, Y1_unit, Y1_comment = columns[:][2]
_, Y2_name, Y2_unit, Y2_comment = columns[:][4]

plot_Y1 = dataframe.Values.iloc[:, 0][0].lower() == "yes" and Y1.any() # True if the cell contains 'yes' and column has values
plot_Y2 = dataframe.Values.iloc[:, 0][1].lower() == "yes" and Y2.any()
minorticks = dataframe.Values.iloc[:, 0][2].lower() == "yes"
detectpeaks = dataframe.Values.iloc[:, 0][3].lower() == "yes"
scalelog = dataframe.Values.iloc[:, 0][4] == "log"  # True if the cell contains 'log'
curvefit = None if not type(dataframe.Values.iloc[:, 0][5]) == str else dataframe.Values.iloc[:, 0][5]
guesses = None if not type(dataframe.Values.iloc[:, 0][6]) == str else [float(number) for number in dataframe.Values.iloc[:, 0][6].split(" ")]
X_leastcount = None if np.isnan(dataframe.Values.iloc[:, 0][7]) else float(dataframe.Values.iloc[:, 0][7])
Y1_leastcount = None if np.isnan(dataframe.Values.iloc[:, 0][8]) else float(dataframe.Values.iloc[:, 0][8])
Y2_leastcount = None if np.isnan(dataframe.Values.iloc[:, 0][9]) else float(dataframe.Values.iloc[:, 0][9])

linewidth = 0 if curvefit else 1.1  # only scatter plot if linearfit

logging.info(f"""
Plot_Y1: {plot_Y1}
Plot_Y2: {plot_Y2}
Minorticks: {minorticks}
Detect Extrema: {detectpeaks}
ScaleLog: {scalelog}
Curvefit: {curvefit}
Guesses: {guesses}
X_leastcount: {X_leastcount}
Y1_leastcount: {Y1_leastcount}
Y2_leastcount: {Y2_leastcount}
""")

# Not Dynamic
colors = {
    "black": (.15, .15, .15, .85),
    "red": (.70, .15, .15, .85),
    "faded black": (.15, .15, .15, .60),
    "faded red": (.70, .15, .15, .60)
}


# Plot
if scalelog: plt.yscale('symlog', base=np.e, linthresh=1)  # linear from -1 to +1 else logarithmic from both sides
if plot_Y1: plt.errorbar(X, Y1, Y1E if not Y1E.any() else (Y1_leastcount if Y1_leastcount else None), X_leastcount if X_leastcount else None, label=Y1_comment, linewidth=linewidth, ecolor=colors['black'], marker='o')
if plot_Y2: plt.errorbar(X, Y2, Y2E if not Y2E.any() else (Y2_leastcount if Y2_leastcount else None), X_leastcount if X_leastcount else None, label=Y2_comment, linewidth=linewidth, ecolor=colors['black'], marker='s')
if detectpeaks: 
    if plot_Y1:
        x0s = derivative.maxima_minima(X, Y1)[0]
        logging.info(f"Extrema for Y1: {x0s}")
        visual.vline(x0s, label=f"Extrema for {Y1_comment}", color=colors['faded black'])
    if plot_Y2:
        x0s = derivative.maxima_minima(X, Y2)[0]
        logging.info(f"Extrema for Y2: {x0s}")
        visual.vline(x0s, label=f"Extrema for {Y2_comment}", color=colors['faded red'])
if curvefit:
    X_fit = np.linspace(np.min(X), np.max(X), len(X)*500)
    def __fit__(Y, label, color):
        fit, vars, pout, perr = fitting.curvefit(X, Y, curvefit, guesses)
        legendstr = f"Curve Fitting for {label}\n$\\hookrightarrow$ "+"\n$\\hookrightarrow$".join([var + " = " + error.nist_format(val, err) for var, val, err in zip(vars, pout, perr)])
        plt.plot(X_fit, fit(X_fit), label=legendstr, marker='', color=color, linestyle="-")
    if plot_Y1: __fit__(Y1, Y1_comment, colors['red'])    
    if plot_Y2: __fit__(Y2, Y2_comment, colors['red'])

        

# Decorations
if minorticks: plt.minorticks_on()
plt.xlabel(f"{X_name} ({X_unit})")
plt.ylabel(f"{Y1_name} ({Y1_unit})")
plt.tight_layout()
plt.legend()


# Save and Show
plt.savefig(output_fpath)
if platform == 'linux' or platform == 'linux2': subprocess.Popen(["xdg-open", output_fpath])
elif platform == 'win32': subprocess.Popen([output_fpath])


# ints = intensity * (cos(pi*d*sin(((x-shift)/1.2))/655e-9) * (sinc(pi*a*sin(((x-shift)/1.2))/(655e-9*pi))))**2
# ints = intensity * sinc(d*sin((x-shift)/0.8)/655e-9)**2



