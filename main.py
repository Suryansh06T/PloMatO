from Library import fitting, derivative, visualize, error, color, parse
from types import SimpleNamespace
from subprocess import Popen
import matplotlib.pyplot as plt
from pathlib import Path
from sys import platform, argv
import numpy as np
import logging
import os



## Set paths
root_filepath = Path(__file__).parent
data_fpath = root_filepath / Path("plot.odf")
stylesheet_fpath = root_filepath / Path("Assets") / Path("origin.mplstyle")
output_fpath = root_filepath / Path("Assets") / Path("output.png")

## State Variables
mode = "spreadsheet"


## If run from Obsidian ('obsidian' is passed as argument)
if len(argv) > 1 and argv[1] == 'obsidian': 
    mode = 'obsidian'
    data_fpath = Path(os.environ.get("PLOMATO_MD_PATH", str(Path.home() / "Obsidian" / "plomato.md")))


## Fetch data
plt.style.use(stylesheet_fpath)
logging.basicConfig(level=logging.INFO)
if mode == 'spreadsheet': dt = SimpleNamespace(**parse.ods(data_fpath))
elif mode == 'obsidian': dt = SimpleNamespace(**parse.md(data_fpath))

# Plot
dt.linewidth = 1.1
if dt.scale and dt.scale.lower() == 'log': plt.yscale('symlog', base=np.e, linthresh=1)  # linear from -1 to +1 else logarithmic from both sides
if dt.plot_Y1: plt.errorbar(dt.X, dt.Y1, dt.y1e, dt.xlc, label=dt.Y1_comment, linewidth=dt.linewidth, ecolor=color.black, marker='o')
if dt.plot_Y2: plt.errorbar(dt.X, dt.Y2, dt.y2e, dt.xlc, label=dt.Y2_comment, linewidth=dt.linewidth, ecolor=color.black, marker='s')
if dt.extrema:
    if dt.extrema.lower() == 'yes': 
        if dt.plot_Y1: visualize.extrema(dt.X, dt.Y1, label=dt.Y1_comment, color=color.a60black)
        if dt.plot_Y2: visualize.extrema(dt.X, dt.Y2, label=dt.Y2_comment, color=color.a60red)
    else:
        lst = eval('['+dt.extrema+']')
        if dt.plot_Y1: visualize.vline(lst[0], label="Extrema of " + dt.Y1_comment)
        if dt.plot_Y2: visualize.vline(lst[1], label="Extrema of " + dt.Y2_comment)
# if dt.curve:
#     if dt.plot_Y1: visualize.curvefit(dt.X, dt.Y1, dt.curve, dt.guess, dt.Y1_comment)    
#     if dt.plot_Y2: visualize.curvefit(dt.X, dt.Y2, dt.curve, dt.guess, dt.Y2_comment)

        

# Decorations
plt.minorticks_on()
plt.xlabel(f"{dt.X_name} ({dt.X_unit})")
plt.ylabel(f"{dt.Y1_name} ({dt.Y1_unit})")
plt.tight_layout()
plt.legend()


# Save and Show
plt.savefig(output_fpath)
if platform == 'linux' or platform == 'linux2': Popen(["xdg-open", output_fpath])
elif platform == 'win32': Popen([output_fpath])


# ints = intensity_factor * (cos(pi*slit_seperation*sin(((x-central_maxima)/1.2))/655e-9) * (sinc(pi*slit_width*sin(((x-central_maxima)/1.2))/(655e-9*pi))))**2
# ints = intensity * sinc(d*sin((x-shift)/0.8)/655e-9)**2



