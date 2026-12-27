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
peru = dd.load_dataset("northern_peru_dengue_weekly")
print("\nFirst 5 rows of 'northern_peru_dengue_weekly':")
print(peru.head())
print(f"\nShape: {peru.shape}")

# Total cases per year
print("\nCases per year:")
print(peru.groupby("anio")["casos"].sum())

# Check the source, license and authors before using the data
info = dd.dataset_info("northern_peru_dengue_weekly")
print("\nMetadata:")
for field, value in info.items():
    print(f"  {field}: {value}")
