# denguedata – Examples

This page shows how to use `denguedata` to find a dataset, load it, and answer simple
questions with it. Every output below comes from running the code.

## Basic Examples

### Example 1: Finding the datasets of a country

Search the descriptions to see what is available for the country you study.

```python
import denguedata as dd

for name in dd.list_datasets():
    description = dd.dataset_info(name)["Description"]
    if "Peru" in description:
        print(f"{name}: {description}")
```

Output:

```text
northern_peru_dengue_weekly: Weekly dengue cases with sea surface temperature and local climate for 17 coastal provinces of northern Peru (2000–2025).
ucayali_dengue_climate: Monthly confirmed dengue cases with temperature and precipitation in three urban districts of Ucayali, Peru (2018–2023).
```

### Example 2: Loading and exploring a dataset

```python
import denguedata as dd

ucayali = dd.load_dataset("ucayali_dengue_climate")

# Display the first rows
print(ucayali.head())

# Check the shape of the dataset
print(f"\nShape: {ucayali.shape}")

# Check for missing values
print("\nMissing values:")
print(ucayali.isna().sum())
```

Output:

```text
   year  month  temp_max_c  ...  temp_mean_c  precipitation_mm  dengue_cases
0  2018      1        31.0  ...         27.1             131.3           125
1  2018      2        30.8  ...         27.1             277.7            34
2  2018      3        31.8  ...         27.4             126.5            10
3  2018      4        30.8  ...         26.8             248.8            17
4  2018      5        31.0  ...         26.6             169.3            17

[5 rows x 7 columns]

Shape: (72, 7)

Missing values:
year                0
month               0
temp_max_c          0
temp_min_c          0
temp_mean_c         0
precipitation_mm    0
dengue_cases        0
dtype: int64
```

### Example 3: Getting the metadata to cite a dataset

Datasets under CC BY 4.0 require credit to their authors. `dataset_info` has what you need.

```python
import denguedata as dd

info = dd.dataset_info("northern_peru_dengue_weekly")
for field in ("Authors", "URL", "License", "Changes"):
    print(f"{field}: {info[field]}")
```

Output:

```text
Authors: Raúl Yhampiher Evangelista Sifuentes (data: CDC-MINSA, NOAA and NASA POWER)
URL: https://zenodo.org/records/25212840
License: CC BY 4.0
Changes: Converted from Excel (sheet 'Datos') to CSV; dates written as YYYY-MM-DD.
```

## Answering Questions

### Example 4: Which years had the most cases in northern Peru?

`northern_peru_dengue_weekly` covers 17 coastal provinces of Tumbes, Piura, Lambayeque, and
La Libertad. Its column names are in Spanish:

| Column | Meaning | Unit |
|--------|---------|------|
| `departamento` | Department | |
| `provincia` | Province | |
| `anio` | Epidemiological year | |
| `semana` | Epidemiological week (Sunday to Saturday) | 1–53 |
| `fecha` | First day of the week | date |
| `casos` | Reported dengue cases (probable and confirmed) | cases |
| `tsm_nino12` | Sea surface temperature anomaly, Niño 1+2 region (against 1991–2020) | °C |
| `tsm_nino12_abs` | Sea surface temperature, Niño 1+2 region | °C |
| `temp` | Mean air temperature of the week | °C |
| `prec` | Total precipitation of the week | mm |

```python
import denguedata as dd

peru = dd.load_dataset("northern_peru_dengue_weekly")
cases_by_year = peru.groupby("anio")["casos"].sum()
print(cases_by_year.nlargest(5))
```

Output:

```text
anio
2023    149009
2024     95828
2017     55722
2015     30258
2001     20033
Name: casos, dtype: int64
```

### Example 5: Was the climate of those years unusual?

Compare the five years with the most cases against the average of the whole period.

```python
import denguedata as dd

peru = dd.load_dataset("northern_peru_dengue_weekly")
by_year = peru.groupby("anio").agg(
    cases=("casos", "sum"),
    sea_anomaly=("tsm_nino12", "mean"),
    weekly_rain=("prec", "mean"),
)
print(by_year.nlargest(5, "cases").round(2))

print("\nAverage of all years:")
print(by_year.mean().round(2))
```

Output:

```text
       cases  sea_anomaly  weekly_rain
anio                                  
2023  149009         2.06         6.90
2024   95828        -0.04         3.32
2017   55722         0.05        10.25
2015   30258         1.45         4.78
2001   20033        -0.47         4.37

Average of all years:
cases          16948.23
sea_anomaly       -0.02
weekly_rain        3.21
dtype: float64
```

In 2023, the year with the most cases, the sea was the warmest of the period and rainfall was
twice the average. In 2024, the second highest, both were close to normal. The climate alone
does not explain the outbreaks, so treat this as a starting point and not as proof of a cause.

### Example 6: Which regions of the Philippines reported the most cases?

```python
import denguedata as dd

philippines = dd.load_dataset("philippines_dengue")
cases_by_region = philippines.groupby("Region")["Dengue_Cases"].sum()
print(cases_by_region.nlargest(5))
```

Output:

```text
Region
Region IV-A    163029
Region III     131064
Region VI      117523
NCR            115966
Region VII     110683
Name: Dengue_Cases, dtype: int64
```
