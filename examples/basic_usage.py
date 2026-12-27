"""
Basic usage example for denguedata.

Run from the root of the repository:
    pip install -e .
    python examples/basic_usage.py
"""

import denguedata as dd

print("=== denguedata: Basic Usage Example ===")

# List all available datasets
names = dd.list_datasets()
print(f"\n{len(names)} datasets available:")
for name in names:
    print(f"  - {name}")

# Load weekly dengue cases in northern Peru
northern_peru_dengue_weekly_001 = dd.load_dataset("northern_peru_dengue_weekly")
print("\nFirst 5 rows of 'northern_peru_dengue_weekly':")
print(northern_peru_dengue_weekly_001.head())
print(f"\nShape: {northern_peru_dengue_weekly_001.shape}")

# Total cases per year ("anio" is the year column)
print("\nCases per year:")
print(northern_peru_dengue_weekly_001.groupby("anio")["casos"].sum())

# Check the source, license and authors before using the data
info = dd.dataset_info("northern_peru_dengue_weekly")
print("\nMetadata:")
for field, value in info.items():
    print(f"  {field}: {value}")
