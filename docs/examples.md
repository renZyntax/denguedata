# denguedata – Examples

This page provides practical examples of using `denguedata` for data analysis and
exploration. Every output comes from running the code.

## Basic Examples

### Example 1: Loading and Exploring a Dataset

Learn how to load a dataset and perform basic exploration.

```python
import denguedata as dd

# Load the monthly dengue cases and climate of Ucayali, Peru
ucayali_dengue_climate_001 = dd.load_dataset("ucayali_dengue_climate")

# Display first few rows
print(ucayali_dengue_climate_001.head())

# Check dataset shape
print(f"\nDataset shape: {ucayali_dengue_climate_001.shape}")

# View column names
print(f"\nColumns: {list(ucayali_dengue_climate_001.columns)}")

# Get summary statistics
print("\nSummary statistics:")
print(ucayali_dengue_climate_001.describe())

# Check for missing values
print("\nMissing values:")
print(ucayali_dengue_climate_001.isnull().sum())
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

Dataset shape: (72, 7)

Columns: ['year', 'month', 'temp_max_c', 'temp_min_c', 'temp_mean_c', 'precipitation_mm', 'dengue_cases']

Summary statistics:
             year      month  ...  precipitation_mm  dengue_cases
count    72.00000  72.000000  ...         72.000000     72.000000
mean   2020.50000   6.500000  ...        157.106944    319.472222
std       1.71981   3.476278  ...         95.277610    466.278735
min    2018.00000   1.000000  ...         16.800000      1.000000
25%    2019.00000   3.750000  ...         78.575000     17.000000
50%    2020.50000   6.500000  ...        132.350000    168.500000
75%    2022.00000   9.250000  ...        240.675000    323.250000
max    2023.00000  12.000000  ...        387.600000   2095.000000

[8 rows x 7 columns]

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

### Example 2: Exploring Dengue Incidence and Climate in Cali, Colombia

```python
import denguedata as dd

cali_dengue_climate_001 = dd.load_dataset("cali_dengue_climate")
print(cali_dengue_climate_001.head())
print(f"\nDataset shape: {cali_dengue_climate_001.shape}")
print(f"\nColumns: {list(cali_dengue_climate_001.columns)}")
```

Output:

```text
         Date  Incidence  ...  Mean Temperature  Min Temperature
0  2015-01-01       1316  ...         25.155642        19.461290
1  2015-02-01       1764  ...         25.454663        20.309524
2  2015-03-01       1988  ...         25.054167        19.870161
3  2015-04-01       2314  ...         24.857424        19.764444
4  2015-05-01       2385  ...         25.175000        20.174462

[5 rows x 7 columns]

Dataset shape: (84, 7)

Columns: ['Date', 'Incidence', 'Precipitation', 'Relative Humidity', 'Max Temperature', 'Mean Temperature', 'Min Temperature']
```

### Example 3: Listing All Available Datasets

```python
import denguedata as dd

datasets = dd.list_datasets()
print(f"{len(datasets)} datasets")
print("\n".join(datasets))
```

Output:

```text
27 datasets
araguaina_dengue_age_groups
bangladesh_dengue
bangladesh_dengue_annual
bangladesh_dengue_daily
bangladesh_dengue_division_monthly
bangladesh_dengue_monthly
brazil_dengue_microregions
brazil_dengue_patterns_2010_2019
brazil_dengue_patterns_2020_2022
brazil_dengue_thermal_anomalies
cali_dengue_climate
campinas_dengue_climate
central_java_dengue_tuberculosis
global_dengue_occurrences
jamalpur_dengue_hematology
mexico_dengue_incidence
munshiganj_dengue_clinical
nepal_dengue_environment
northern_peru_dengue_weekly
philippines_dengue
philippines_dengue_incidence
reunion_dengue_weekly
sri_lanka_dengue_climate
ucayali_dengue_climate
usa_dengue_weekly_2014
usa_mexico_dengue_socioeconomic
west_java_dengue_annual
```

### Example 4: Finding the Datasets of a Country

Search the descriptions to see what is available for the country you study.

```python
import denguedata as dd

for name in dd.list_datasets():
    description = dd.dataset_info(name)["Description"]
    if "Peru" in description:
        print(name)
        print(f"  {description}")
```

Output:

```text
northern_peru_dengue_weekly
  Weekly dengue cases with sea surface temperature and local climate for 17 coastal provinces of northern Peru (2000–2025).
ucayali_dengue_climate
  Monthly confirmed dengue cases with temperature and precipitation in three urban districts of Ucayali, Peru (2018–2023).
```

### Example 5: Getting the Metadata to Cite a Dataset

Datasets under CC BY 4.0 require credit to their authors. Use `dataset_info` to get it.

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

### Example 6: Which Years Had the Most Cases in Northern Peru?

`northern_peru_dengue_weekly` covers 17 coastal provinces of Tumbes, Piura, Lambayeque, and
La Libertad. Its column names are in Spanish:

| Column | Meaning | Unit |
|--------|---------|------|
| `departamento` | Department | |
| `provincia` | Province | |
| `anio` | Epidemiological year (*año*, written without ñ by its author) | |
| `semana` | Epidemiological week (Sunday to Saturday) | 1–53 |
| `fecha` | First day of the week | date |
| `casos` | Reported dengue cases (probable and confirmed) | cases |
| `tsm_nino12` | Sea surface temperature anomaly, Niño 1+2 region (against 1991–2020) | °C |
| `tsm_nino12_abs` | Sea surface temperature, Niño 1+2 region | °C |
| `temp` | Mean air temperature of the week | °C |
| `prec` | Total precipitation of the week | mm |

```python
import denguedata as dd

northern_peru_dengue_weekly_001 = dd.load_dataset("northern_peru_dengue_weekly")

# Add the weekly cases of each year ("anio")
cases_by_year = northern_peru_dengue_weekly_001.groupby("anio")["casos"].sum()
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

### Example 7: Was the Climate of Those Years Unusual?

Compare the five years with the most cases against the average of the whole period.

```python
import denguedata as dd

northern_peru_dengue_weekly_001 = dd.load_dataset("northern_peru_dengue_weekly")
by_year = northern_peru_dengue_weekly_001.groupby("anio").agg(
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

### Example 8: Which Regions of the Philippines Reported the Most Cases?

```python
import denguedata as dd

philippines_dengue_001 = dd.load_dataset("philippines_dengue")
cases_by_region = philippines_dengue_001.groupby("Region")["Dengue_Cases"].sum()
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
