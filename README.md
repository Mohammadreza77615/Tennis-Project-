# Professional Tennis: Exploratory Data Analysis

An exploratory analysis of professional tennis match, player, and prediction data. The Jupyter notebook combines raw Parquet files, cleans and validates records, and explores player demographics, match statistics, and the predictive performance of bookmaker odds and crowd votes. Narrative text in the notebook is primarily in Persian.

## Repository contents

| File | Description |
| --- | --- |
| [notebooks/EDA Tennis Project.ipynb](notebooks/EDA%20Tennis%20Project.ipynb) | Original analysis notebook and saved outputs |
| `scripts/check_data.py` | Checks for the 15 consolidated filenames expected by the notebook |
| `tests/` | Tests for the dataset filename check |
| `data/` | Instructions and an ignored location for local data |
| `requirements.txt` | Unpinned notebook dependencies |
| `.gitignore` | Git exclusions for common Python and notebook files |

The raw data, intermediate CSV batches, and final Parquet datasets are **not included**. Their origin, license, and download location are not documented in this repository. You must obtain appropriate data and permission separately. The notebook's saved outputs can be viewed on GitHub without running the analysis.

## Analysis overview

The notebook describes a collection of more than 440,000 raw Parquet files across 60 daily folders, consolidated into 15 datasets, including events, players, scores, tournaments, match statistics, odds, and votes. It also:

- Combines batches into datasets such as `event_complete.parquet`.
- Filters matches using rules for winner, set duration, and number of games.
- Uses tournament information to infer some missing gender values and BMI-based imputation for some missing height or weight values. These assumptions may introduce bias.
- Examines demographics, match duration, player performance, and differences across groups.
- Compares predictions based on bookmaker odds and crowd votes.

The original notebook reports the following descriptive results:

- 2,644 unique players from 105 countries; average player height of 182.2 cm and 11.6% left-handed among records with known handedness.
- Average match duration of 88.9 minutes and 5.63 aces per match; 66.3% of matches had two sets and 33.7% had three sets under the notebook's filters.
- Popko D. had the most wins (28) and longest winning streak (21) in the analyzed sample. A composite score identified the USA as the leading country using the notebook's selected weights.
- Bookmaker and crowd predictions achieved approximately 69.3% and 68.6% accuracy respectively.

These are historical notebook results on its original data; they have not been independently reproduced here and should not be interpreted as evidence of future predictive performance.

## Setup

The notebook metadata identifies Python 3.11.8. Create a virtual environment and install Jupyter and the libraries imported by the notebook:

```bash
python -m venv .venv
```

Activate the environment (`.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux), then run:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

`fastparquet` is an optional fallback used by one loader. Package versions were not captured in the repository, so exact environment reproduction is not guaranteed.

## Running the notebook

1. Obtain the relevant source data and inspect its schema and usage terms. If using already-consolidated data, the notebook expects 15 files named `<dataset>_complete.parquet`; see the `TennisDataExplorer` cell for the full list.
2. Optionally run `python scripts/check_data.py path/to/consolidated-data` to identify missing filenames. This check does not validate the files' contents or schema.
3. Open `notebooks/EDA Tennis Project.ipynb` in Jupyter and replace the hard-coded input and output paths throughout the cells with your own paths. The data-integration cells also expect intermediate CSV batches; having the final Parquet files alone does not make the entire pipeline runnable from the first cell.
4. Review cells before running them: some create or overwrite output files and can require substantial time, disk space, and memory. Execute the integration stages only when their inputs are available; run analysis cells in dependency order.

The filename-check utility can be tested without external packages: `python -m unittest discover -s tests`.

## Limitations

The project is an exploratory notebook, not a packaged or tested application. Missing source data, hard-coded paths, unspecified dependency versions, and cleaning assumptions limit reproducibility. Statistics describe the analyzed dataset and do not establish causation or performance on other data. Review the saved outputs and methodology before reusing results.
