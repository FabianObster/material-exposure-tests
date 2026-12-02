import pandas as pd

def calculate_import_reliance(imports, domestic_extraction):
    denominator = imports + domestic_extraction
    if denominator == 0:
        return 0.0
    return imports / denominator

def calculate_hhi(shares):
    values = pd.Series(shares, dtype="float64").dropna()
    if values.empty:
        return 0.0
    return float((values ** 2).sum())

def calculate_supplier_hhi(frame):
    """Return supplier HHI from a frame containing import_tonnes."""
    total = frame["import_tonnes"].sum()
    if total <= 0:
        return 0.0
    shares = frame["import_tonnes"] / total
    return calculate_hhi(shares)
