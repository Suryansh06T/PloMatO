from scipy.stats import linregress
from scipy.optimize import curve_fit as scipy_curvefit
from matplotlib import pyplot as plt
from numpy import sqrt, diag
import logging
import re
logging.basicConfig(level=logging.INFO)


def linearfit(X, Y, label='', color=(.7, .15, .15)):
    slope, intercept, r, p, error = linregress(X, Y)
    fitting_data = f"""
    - Pearson's $=  {r:.5g}$
    - Slope $=  {slope:.5g} \\pm {error:.5g}$
    - Intercept $=  {intercept:.5g}$"""
    Yf = slope*X + intercept
    plt.plot(X, Yf, label=f"Linear Fit for {label}{fitting_data}", marker='', color=color)


def curvefit(X, Y, fn:str, guess):
    variables = []
    errors, variable_namespace, namespace = True, {}, {}
    while errors:
        try:
            exec("from numpy import *\n"+fn, variable_namespace)
            errors = False
        except NameError as ne:
            variable = str(ne).split(' ')[1][1:-1]
            exec(f"{variable} = 1", variable_namespace)
            variables.append(variable)

    variables.remove('x')
    varstring = ', '.join(variables)
    exec(f"from numpy import *\ndef f(x, {varstring}): return {fn}", namespace)
    pout, pcov = scipy_curvefit(namespace['f'], X, Y, guess)
    logging.info(f"Function fit || Function: {fn}    Parameters: {pout}")

    fitstring = f"from numpy import *\ndef fit(x): return {fn}"
    for idx, variable in enumerate(variables): fitstring = re.sub(f"\\b{variable}\\b", str(pout[idx]), fitstring)
    exec(fitstring, namespace)
    perr = sqrt(diag(pcov))
    print(fitstring)
    return namespace['fit'], variables, pout, perr


if __name__ == '__main__':
    import numpy as np
    from matplotlib import pyplot as plt

    X = np.linspace(-10, 10, 10)
    Y = 2.14**(np.sin(X)/10)
    fit, var, pout, perr = curvefit(X, Y, "aster**(sin(x)*coverance)", [2, 0])
    print(fit, var, pout, perr)
    plt.plot(X, Y, marker='s', linewidth=0)
    X = np.linspace(-10, 10, 100)
    plt.plot(X, fit(X))
    plt.show()
