from src.material_exposure.indicators import (
    calculate_import_reliance,
    calculate_hhi,
)

def test_import_reliance():
    assert calculate_import_reliance(80, 20) == 0.8

def test_zero_import_reliance_denominator():
    assert calculate_import_reliance(0, 0) == 0.0

def test_hhi_two_equal_suppliers():
    assert calculate_hhi([0.5, 0.5]) == 0.5
