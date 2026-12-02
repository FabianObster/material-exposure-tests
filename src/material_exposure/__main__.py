from pathlib import Path
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "sample" / "supplier_imports.csv"
SQL = ROOT / "sql" / "aggregate_exposure.sql"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Run the aggregation using DuckDB SQL. The data path is passed as a parameter.
con = duckdb.connect()
query = SQL.read_text(encoding="utf-8")
summary = con.execute(query, {"data_path": str(DATA)}).df()

# Supplier shares and HHI are calculated from the original supplier-level rows.
raw = pd.read_csv(DATA)
supplier_totals = (
    raw.groupby(["reporting_country", "material", "year", "supplier_country"],
                as_index=False)["import_tonnes"].sum()
)
total_imports = supplier_totals.groupby(
    ["reporting_country", "material", "year"]
)["import_tonnes"].transform("sum")
supplier_totals["supplier_share"] = supplier_totals["import_tonnes"] / total_imports
supplier_hhi = (
    supplier_totals.assign(squared_share=lambda x: x["supplier_share"] ** 2)
    .groupby(["reporting_country", "material", "year"], as_index=False)
    ["squared_share"].sum()
    .rename(columns={"squared_share": "supplier_hhi"})
)

summary["import_reliance"] = summary["total_imports_tonnes"] / (
    summary["total_imports_tonnes"] + summary["domestic_extraction_tonnes"]
)
summary["import_reliance"] = summary["import_reliance"].fillna(0)
summary = summary.merge(
    supplier_hhi, on=["reporting_country", "material", "year"], how="left"
)
summary["supplier_hhi"] = summary["supplier_hhi"].fillna(0)

summary.to_csv(OUT / "exposure_summary.csv", index=False)

# Plot the latest year in the sample for each reporting-country/material pair.
latest = summary.sort_values("year").groupby(
    ["reporting_country", "material"], as_index=False
).tail(1)
latest = latest.sort_values("import_reliance", ascending=True)

fig, ax = plt.subplots(figsize=(10, 5))
labels = latest["reporting_country"] + " | " + latest["material"]
ax.barh(labels, latest["import_reliance"])
ax.set_xlim(0, 1)
ax.set_xlabel("Import reliance (imports / imports + domestic extraction)")
ax.set_title("Material import exposure (synthetic sample data)")
fig.tight_layout()
fig.savefig(OUT / "import_reliance.png", dpi=160)
plt.close(fig)

print(f"Analysis complete. Results: {OUT}")
