# Material Exposure Analysis

A small, reproducible Python project demonstrating data ingestion, SQL aggregation,
and quantitative indicators for material import exposure.
## What it does

- Loads a tidy CSV file with material, reporting country, supplier country, year,
  imports, and domestic extraction.
- Uses DuckDB SQL to aggregate imports and calculate supplier shares.
- Calculates import reliance and supplier-country HHI.
- Exports a results CSV and a PNG chart.
- Includes a basic unit test for the indicators.

## Run locally

From this project directory:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
python -m src.material_exposure
pytest
```

Generated outputs are written to `outputs/`.

## Indicators

Import reliance is defined here as:

`imports / (imports + domestic extraction)`

Supplier concentration is measured as the Herfindahl-Hirschman Index (HHI):

`sum(supplier_share ** 2)`

HHI ranges from close to 0 (many small suppliers) to 1 (one supplier).
These are descriptive indicators, not a complete supply-chain risk model.

## Data schema

`data/sample/supplier_imports.csv` contains one row per reporting country,
material, year, and supplier country. All quantities are in metric tonnes.
