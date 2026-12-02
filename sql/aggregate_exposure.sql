SELECT
    reporting_country,
    material,
    year,
    SUM(import_tonnes) AS total_imports_tonnes,
    MAX(domestic_extraction_tonnes) AS domestic_extraction_tonnes
FROM read_csv_auto($data_path)
GROUP BY reporting_country, material, year
ORDER BY reporting_country, material, year;
