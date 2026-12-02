# Audible data cleaning

An educational pandas notebook for cleaning author/narrator text, prices, release dates and audiobook durations. This is not a production ingestion service or a claim about the full Audible catalogue.

## Files and data availability

- `audible-cleaning.ipynb`: original analysis, with a corrected duration transformation.
- `durations.py`: independently testable duration parser used by the notebook.
- `tests/test_durations.py`: original-bug and edge-case regressions; no dataset or network required.
- **Not included:** `audible_uncleaned.csv`. The notebook's original Kaggle link is retained as a historical pointer, not verification of the dataset's origin or permission to redistribute it. Obtain a permitted copy, record its source/version and applicable terms, and do not commit restricted data. No dataset license is granted here.

Put the CSV at `data/audible_uncleaned.csv` or set `AUDIBLE_DATA_PATH` to its path. Run from the repository root. Required columns are `author`, `narrator`, `stars`, `price`, `releasedate` and `time`; other source columns are retained. Dates are expected in day-month-two-digit-year format (`%d-%m-%y`); prices use numeric text/commas or `Free`. The original rating filtering remains an educational source-specific choice, not a complete rating-validation policy.

## Duration contract

`convert_time_to_minutes` accepts hours and/or minutes, singular/plural and case-insensitive: `6 hrs and 1 min` → 361, `45 mins` → 45, `1 hr` → 60. Long unit names (`hour`, `minutes`) are also accepted. Missing/blank/NaN inputs stay unknown (`None`, converted to nullable `Int64` in pandas). Unsupported text, negative/fractional quantities and bare numbers raise `ValueError`; they never silently become zero.

The raw `time` column is preserved beside `Time_in_Minutes` and `duration_missing`. A zero duration is distinguishable from an unknown duration. Inspect the conversion before using duration summaries.

## Setup and checks

Use Python **3.11** in an isolated environment. For example in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m ruff check durations.py tests
```

On POSIX, activate with `source .venv/bin/activate` instead. `requirements.txt` is the notebook runtime; `requirements-dev.txt` adds the checker. Test discovery uses only stdlib unittest, not pytest.

After supplying permitted input, select this environment in your notebook editor and run `audible-cleaning.ipynb` from top to bottom. For a noninteractive run that does not overwrite the committed notebook:

```powershell
python -m ipykernel install --sys-prefix --name python3
python -c "import nbformat; from nbclient import NotebookClient; nb=nbformat.read('audible-cleaning.ipynb', as_version=4); NotebookClient(nb, timeout=180, kernel_name='python3').execute(); nbformat.write(nb, 'audible-cleaning.executed.ipynb')"
```

The full notebook has **not** been rerun against its unavailable original CSV. Pre-duration displays are retained historical evidence, not fresh results. Duration-dependent outputs were cleared after the parser fix; no replacement data, metrics or findings were fabricated. Original history remains in Git.
