import numpy as np

def nist_format(value, error):
    if not np.isfinite(error) or error == 0: return f"{value} ± {error}"

    e = int(np.floor(np.log10(abs(error))))          # exponent of error
    first_digit = int(abs(error) / 10**e)            # leading digit
    sig = 2 if first_digit == 1 else 1               # 2 sig figs if first digit = 1

    step = 10**(e - (sig - 1))                       # rounding unit (quantum)

    # round error to 1 or 2 sig figs
    err_r = np.round(error / step) * step

    # round value to same quantum
    val_r = np.round(value / step) * step

    # decimals if step < 1, else no decimals
    decimals = max(0, -int(np.floor(np.log10(float(step)))))

    return f"${val_r:.{decimals}f} \\pm {err_r:.{decimals}f}$"


if __name__ == "__main__":
    print(nist_format(0.9876, 0.0456))   # 0.99 ± 0.05
    print(nist_format(2.3456, 0.1234))   # 2.35 ± 0.12  (two sig figs since leading digit = 1)
    print(nist_format(12345, 678))       # 12300 ± 700
    print(nist_format(1303.7923460627717, 8.556825710158128e+21))