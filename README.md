# PloMatO

**Origin-style publication plots from a spreadsheet or a Markdown table.**

PloMatO reads an `.ods` lab data sheet (or an Obsidian-style Markdown table) and produces a clean Matplotlib figure using the bundled `Assets/origin.mplstyle` stylesheet. It is a small helper for physics lab reports where the data lives in a LibreOffice Calc sheet and the plot needs to look consistent every time.

![Sample output](Assets/output.png)

## Features

- **Two input modes**
  - `plot.odf` — a structured ODS spreadsheet with `X`, `Y1`, `Y2`, `Y1E`, `Y2E` columns.
  - `--obsidian` / `obsidian` argument — a Markdown table with the same column layout.
- **Origin-like styling** via `Assets/origin.mplstyle`.
- **Error bars** from explicit uncertainty columns or a least-count value.
- **Optional extras**: logarithmic y-axis, extrema markers/guides, and the scaffolding for curve fitting.
- Saves the figure to `Assets/output.png` and opens it in the default viewer.

## Requirements

Python 3 with:

```bash
pip install -r requirements.txt
```

`matplotlib`, `numpy`, `pandas`, `scipy`, `odfpy`, `markdown`, `lxml`, `beautifulsoup4`, and `html5lib`.

## Usage

1. Edit `plot.odf` (the included example data sheet) or point `PLOMATO_MD_PATH` at a Markdown table.
2. Run:

```bash
python3 main.py              # read plot.odf
python3 main.py obsidian     # read the Markdown table at $PLOMATO_MD_PATH
```

The output is written to `Assets/output.png`.

### Input layout

The ODS reader expects four header rows describing the `X`, `Y1`, `Y2` names, units, and comments, followed by numeric columns and an options block:

| Section | Options |
| --- | --- |
| Values | `Plot Y1`, `Plot Y2`, `Minorticks`, `Extrema`, `Scale Y`, `Curve`, `Guess` |
| Least count | `X`, `Y1`, `Y2` |

For Markdown input, use the same column names and an options table with rows such as `Plot Y1`, `Plot Y2`, `LCount X`, `LCount Y1`, `LCount Y2`, `Scale Y`, `Extrema`, `Curve`, and `Guess`.

### Markdown path

Set the path to your Markdown table with an environment variable:

```bash
export PLOMATO_MD_PATH="$HOME/Obsidian/plomato.md"
python3 main.py obsidian
```

## Project layout

| Path | Purpose |
| --- | --- |
| `main.py` | Entry point and plotting script |
| `Library/` | Parsing (`parse.py`), plotting helpers, fitting, derivatives, error handling, and writeback |
| `Assets/origin.mplstyle` | Matplotlib stylesheet |
| `plot.odf` | Example ODS input |
| `Assets/output.png` | Example output |

## License

MIT — see [LICENSE](LICENSE).
