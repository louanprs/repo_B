# Figure 2 coordinate and regime dataset — workshop edition

## Purpose
Reproduce a scatter plot of R0 (horizontal axis) against pa (vertical axis), distinguishing the four observed regime codes by marker shape. All 225 records from the supplied workbook are included without filtering, rounding, aggregation or unit conversion.

## Start here
- Input: data/figure2_observations.csv (UTF-8, comma-delimited, header row, decimal point)
- Variable descriptions: metadata/data_dictionary.csv.
- Repository metadata: metadata/record.json (DataCite-inspired training record).
- Python workflow: Python 3.10+; install dependencies with `python -m pip install -r requirements.txt`, then run `python scripts/plot_figure2.py`. Output: outputs/figure2_python.png.
- MATLAB workflow: MATLAB R2020a or later (base MATLAB); run `run('scripts/plot_figure2.m')` from the repository root. Output: outputs/figure2_matlab.png.
- Both scripts resolve paths relative to their own location and check row and regime counts before plotting.
- A reference plot is provided in outputs/reference_scatter.png. It is a teaching reconstruction, not a claim to reproduce the publication's exact visual design.
- Verification: compare data row count (225), regime counts (0:68, 1:67, 2:73, 3:17), and axis ranges with metadata/validation.txt. SHA-256 checksums are in SHA256SUMS.txt.

## Access and reuse
Files are accessible within this distributed workshop archive without authentication. Use this copy only for the intended workshop; verify rights with the data owner before further sharing or reuse.

## Scientific context
Treat R0 as micrometres (µm) and pa as kilopascals (kPa). Regime codes 0–3 are categories.
