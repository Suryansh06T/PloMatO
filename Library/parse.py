from pandas import read_excel, read_html, notna, isna
import markdown


def frm(df, *attrs):
    return [df[att] if att in df else None for att in attrs]

def frmloc(df, *attrs):
    return [df.loc[att].iloc[0] if notna(df.loc[att].iloc[0]) else None for att in attrs]

def ods(fpath):
    dataframe = read_excel(fpath, header=[0, 1, 2, 3])
    columns = dataframe.columns
    X, Y1, Y2 = dataframe.X.iloc[:, 0], dataframe.Y1.iloc[:, 0], dataframe.Y2.iloc[:, 0]
    Y1E, Y2E = dataframe.Y1E.iloc[:, 0], dataframe.Y2E.iloc[:, 0]
    _, X_name, X_unit, X_comment = columns[:][1]
    _, Y1_name, Y1_unit, Y1_comment = columns[:][2]
    _, Y2_name, Y2_unit, Y2_comment = columns[:][4]

    plot_Y1 = dataframe.Values.iloc[:, 0][0].lower() == "yes" and Y1.any() # True if the cell contains 'yes' and column has values
    plot_Y2 = dataframe.Values.iloc[:, 0][1].lower() == "yes" and Y2.any()
    minorticks = dataframe.Values.iloc[:, 0][2].lower() == "yes"
    extrema = dataframe.Values.iloc[:, 0][3].lower() == "yes"
    scale = dataframe.Values.iloc[:, 0][4] == "log"  # True if the cell contains 'log'
    curve = None if not type(dataframe.Values.iloc[:, 0][5]) == str else dataframe.Values.iloc[:, 0][5]
    guess = None if not type(dataframe.Values.iloc[:, 0][6]) == str else [float(number) for number in dataframe.Values.iloc[:, 0][6].split(" ")]
    X_leastcount = None if isna(dataframe.Values.iloc[:, 0][7]) else float(dataframe.Values.iloc[:, 0][7])
    Y1_leastcount = None if isna(dataframe.Values.iloc[:, 0][8]) else float(dataframe.Values.iloc[:, 0][8])
    Y2_leastcount = None if isna(dataframe.Values.iloc[:, 0][9]) else float(dataframe.Values.iloc[:, 0][9])

    linewidth = 0 if curve else 1.1  # only scatter plot if linearfit
    y1e = Y1E if not Y1E.any() else (Y1_leastcount if Y1_leastcount else None)
    y2e = Y2E if not Y2E.any() else (Y2_leastcount if Y2_leastcount else None)
    xlc = X_leastcount if X_leastcount else None


    return dict(
        plot_Y1 = plot_Y1,
        plot_Y2 = plot_Y2,
        minorticks = minorticks,
        scale = scale,
        extrema = extrema,
        curve = curve,
        guess = guess,
        xlc = xlc,
        y1e = y1e,
        y2e = y2e,
        X = X,
        Y1 = Y1,
        Y2 = Y2,
        X_name = X_name,
        Y1_name = Y1_name,
        Y2_name = Y2_name,
        X_unit = X_unit,
        Y1_unit = Y1_unit,
        Y2_unit = Y2_unit,
        X_comment = X_comment,
        Y1_comment = Y1_comment,
        Y2_comment = Y2_comment,
        linewidth = linewidth
    )

def md(fpath):
    with open(fpath, 'r') as file: raw_txt = file.read()
    raw_html = markdown.markdown(raw_txt, extensions=["tables"])
    opt, data = read_html(raw_html)
    of = opt.drop(columns=["Unnamed: 1"]).set_index("Option")
    df = data.iloc[3:].reset_index(drop=True).astype(float)

    X, Y1, Y2 = frm(df, 'X', 'Y1', 'Y2')
    Y1E, Y2E = frm(df, 'Y1E', 'Y2E')
    X_name, Y1_name, Y2_name = frm(data.iloc[0], 'X', 'Y1', 'Y2')
    X_unit, Y1_unit, Y2_unit = frm(data.iloc[1], 'X', 'Y1', 'Y2')
    X_comment, Y1_comment, Y2_comment = frm(data.iloc[2], 'X', 'Y1', 'Y2')
    plot_Y1, plot_Y2 = frmloc(of, 'Plot Y1', "Plot Y2")
    lcount_X, lcount_Y1, lcount_Y2 = frmloc(of, "LCount X", "LCount Y1", "LCount Y2")
    scale_Y = frmloc(of, "Scale Y")[0]
    extrema = frmloc(of, "Extrema")[0]
    curve, guess = frmloc(of, "Curve", "Guess")
    y1e = Y1E if Y1E else lcount_Y1
    y2e = Y2E if Y2E else lcount_Y2
    linewidth = 0 if curve else 1.1  # only scatter plot if fitting enabled

    dc = dict(
        plot_Y1 = plot_Y1.lower() in ['y', 'yes'] and Y1 is not None,
        plot_Y2 = plot_Y2.lower() in ['y', 'yes'] and Y2 is not None,
        scale = scale_Y,
        extrema = extrema,
        curve = curve,
        guess = guess,
        xlc = lcount_X,
        y1e = y1e,
        y2e = y2e,
        X = X,
        Y1 = Y1,
        Y2 = Y2,
        X_name = X_name,
        Y1_name = Y1_name,
        Y2_name = Y2_name,
        X_unit = X_unit,
        Y1_unit = Y1_unit,
        Y2_unit = Y2_unit,
        X_comment = X_comment,
        Y1_comment = Y1_comment,
        Y2_comment = Y2_comment,
        linewidth = linewidth
    )
    print(*dc.items(), sep='\n')
    return dc
    



if __name__ == "__main__":
    import os
    import sys
    from pathlib import Path

    fpath = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("PLOMATO_MD_PATH", str(Path.home() / "Obsidian" / "plomato.md"))
    )
    md(fpath)
