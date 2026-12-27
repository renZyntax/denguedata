# denguedata

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

The `denguedata` package provides a curated collection of 27 open dengue datasets for data analysis, statistical modeling, and epidemiological research. It covers surveillance counts, incidence rates, climate and environmental indicators, and clinical records from countries in Asia, the Americas, and the Indian Ocean. Every dataset comes from Kaggle, Mendeley Data, or Zenodo and keeps its original license and authors.

## Installation

You can install the `denguedata` package from PyPI:

```bash
pip install denguedata
```

Or get the latest development version from GitHub:

```bash
pip install git+https://github.com/renZyntax/denguedata.git
```

Requires Python 3.8 or higher and `pandas>=1.5`.

## Usage

```python
import denguedata as dd

# List all available datasets
print(dd.list_datasets())

# Load a specific dataset as a pandas DataFrame
df = dd.load_dataset("northern_peru_dengue_weekly")
print(df.head())

# Get dataset metadata (source, license, authors, and changes)
print(dd.dataset_info("northern_peru_dengue_weekly"))
```

See the [examples](https://github.com/renZyntax/denguedata/blob/main/docs/examples.md) to answer questions with the data.

## Available Datasets

| Dataset | Description | Source | License |
|---------|-------------|--------|---------|
| `bangladesh_dengue` | Survey dataset on dengue fever prevalence and clinical characteristics in the Dhaka region of Bangladesh. | [Kaggle](https://www.kaggle.com/datasets/kawsarahmad/dengue-dataset-bangladesh) | CC BY 4.0 |
| `philippines_dengue` | Regional dataset on recorded dengue cases and deaths in the Philippines (2016–2020). | [Kaggle](https://www.kaggle.com/datasets/vincentgupo/dengue-cases-in-the-philippines) | CC0 |
| `philippines_dengue_incidence` | Monthly dengue cases per 100,000 population by region in the Philippines (2008–2016). | [Kaggle](https://www.kaggle.com/datasets/grosvenpaul/dengue-cases-in-the-philippines) | CC0 |
| `campinas_dengue_climate` | Monthly confirmed dengue cases with rainfall and temperature in Campinas, Brazil (1998–2014). | [Kaggle](https://www.kaggle.com/datasets/renangomes/dengue-temperatura-e-chuvas-em-campinassp) | CC0 |
| `bangladesh_dengue_daily` | Daily dengue cases with temperature, rainfall and humidity for the eight divisions of Bangladesh (2022–2025). | [Kaggle](https://www.kaggle.com/datasets/brownsugar297/dengue-and-weather-data-bangladesh-20222025) | CC BY 4.0 |
| `bangladesh_dengue_annual` | Annual hospitalised dengue cases, deaths and case fatality rate in Bangladesh (2000–2026, last year partial). | [Kaggle](https://www.kaggle.com/datasets/mrmajharulislam/bangladesh-dengue-and-daily-weather-2000-2026) | CC BY 4.0 |
| `central_java_dengue_tuberculosis` | Annual dengue and tuberculosis indicators by regency and city in Central Java, Indonesia (2019–2023). | [Kaggle](https://www.kaggle.com/datasets/neevvv/dengue-and-tuberculosis-dataset-2019-2023) | CC BY 4.0 |
| `sri_lanka_dengue_climate` | Monthly dengue cases with temperature, precipitation and humidity by district in Sri Lanka (2019–2021). | [Kaggle](https://www.kaggle.com/datasets/hiruranasinghe/dengue-dataset-with-weather-data-2019-2021) | CC BY 4.0 |
| `usa_dengue_weekly_2014` | Weekly provisional counts of cryptosporidiosis, dengue fever and dengue hemorrhagic fever by reporting area in the United States (2014). | [Kaggle](https://www.kaggle.com/datasets/wadoodali/dengue-fever-diseas-data-of-usa) | CC0 |
| `jamalpur_dengue_hematology` | Hematological profiles of 1,523 patients tested for dengue at Jamalpur General Hospital, Bangladesh (2024). | [Mendeley Data](https://data.mendeley.com/datasets/6fsrsk3mb8/2) | CC BY 4.0 |
| `munshiganj_dengue_clinical` | Clinical and hematological records of 1,018 patients with suspected dengue in Munshiganj, Bangladesh. | [Mendeley Data](https://data.mendeley.com/datasets/673swz9tb4/1) | CC BY 4.0 |
| `northern_peru_dengue_weekly` | Weekly dengue cases with sea surface temperature and local climate for 17 coastal provinces of northern Peru (2000–2025). | [Zenodo](https://zenodo.org/records/25212840) | CC BY 4.0 |
| `ucayali_dengue_climate` | Monthly confirmed dengue cases with temperature and precipitation in three urban districts of Ucayali, Peru (2018–2023). | [Zenodo](https://zenodo.org/records/22878866) | CC BY 4.0 |
| `brazil_dengue_microregions` | Annual reported dengue cases, population and incidence rate for 400 Brazilian microregions (2001–2014). | [Zenodo](https://zenodo.org/records/3489428) | CC BY 4.0 |
| `brazil_dengue_patterns_2010_2019` | Dengue transmission indicators and pattern classification for the 5,570 municipalities of Brazil (2010–2019). | [Zenodo](https://zenodo.org/records/13775186) | CC BY 4.0 |
| `brazil_dengue_patterns_2020_2022` | Dengue transmission indicators and pattern classification for the 5,570 municipalities of Brazil (2020–2022). | [Zenodo](https://zenodo.org/records/13775186) | CC BY 4.0 |
| `brazil_dengue_thermal_anomalies` | Dengue incidence, thermal anomalies and population data for 553 Brazilian microregions (2007–2020). | [Zenodo](https://zenodo.org/records/10404907) | CC BY 4.0 |
| `cali_dengue_climate` | Monthly dengue incidence with precipitation, humidity and temperature in Cali, Colombia (2015–2021). | [Zenodo](https://zenodo.org/records/11122551) | CC0 |
| `nepal_dengue_environment` | Annual dengue cases, incidence and environmental indices for the 77 districts of Nepal (2020–2023). | [Zenodo](https://zenodo.org/records/13626906) | CC BY 4.0 |
| `bangladesh_dengue_monthly` | Monthly hospitalised dengue cases in Bangladesh compiled from DGHS reports (2017–2026). | [Zenodo](https://zenodo.org/records/25099499) | CC BY 4.0 |
| `bangladesh_dengue_division_monthly` | Monthly dengue cases and deaths with climate indicators for the eight divisions of Bangladesh (2020–2025). | [Zenodo](https://zenodo.org/records/25099499) | CC BY 4.0 |
| `reunion_dengue_weekly` | Weekly dengue cases in Réunion (2010–2018); Group.1 is the week and Group.2 the year. | [Zenodo](https://zenodo.org/records/3724830) | CC BY 4.0 |
| `global_dengue_occurrences` | Geolocated occurrences of dengue cases in 88 countries (2013–2017). | [Zenodo](https://zenodo.org/records/4917614) | CC0 |
| `usa_mexico_dengue_socioeconomic` | Annual dengue cases with socio-economic, demographic and climate indicators by region in Mexico and the United States (2011–2018). | [Zenodo](https://zenodo.org/records/4938810) | CC0 |
| `mexico_dengue_incidence` | Annual dengue incidence rates per 100,000 population for the 2,471 municipalities of Mexico (2022–2024). | [Zenodo](https://zenodo.org/records/15336940) | CC BY 4.0 |
| `west_java_dengue_annual` | Annual dengue hemorrhagic fever cases with sanitation, housing and health service indicators for the 27 regencies and cities of West Java, Indonesia (2020–2024). | [Zenodo](https://zenodo.org/records/24542567) | CC BY 4.0 |
| `araguaina_dengue_age_groups` | Probable dengue cases, population and incidence rate by year and age group in Araguaína, Brazil (2016–2026). | [Zenodo](https://zenodo.org/records/25205703) | CC BY 4.0 |

The original file name, authors, and changes made to each dataset are listed in [datasets.md](https://github.com/renZyntax/denguedata/blob/main/datasets.md).

## Notes on the Data

Values are kept as published by their authors, so some datasets need care:

- **Incidence, not counts:** `philippines_dengue_incidence`, `cali_dengue_climate`, and `mexico_dengue_incidence` report rates instead of numbers of cases.
- **Partial periods:** the 2026 figures in `bangladesh_dengue_annual`, `bangladesh_dengue_monthly`, and `araguaina_dengue_age_groups` do not cover the whole year.
- **Missing values:** in `reunion_dengue_weekly`, only 427 of the 949 weeks have a case count.
- **Repeated rows:** `global_dengue_occurrences` has 11 and `jamalpur_dengue_hematology` has 12, as in the original files.
- **More than dengue:** `usa_dengue_weekly_2014` also covers cryptosporidiosis, and `central_java_dengue_tuberculosis` also covers tuberculosis.
- **Unverified origin:** the Kaggle page of `bangladesh_dengue` describes it as survey data, which has not been independently verified. Use it for teaching and practice.

## Author & Project Links

- **Author:** Renzo Enrique Diaz Bautista
- **ORCID:** [0009-0008-4339-5950](https://orcid.org/0009-0008-4339-5950)
- **Documentation:** [https://renzyntax.github.io/denguedata/](https://renzyntax.github.io/denguedata/)
- **Repository:** [https://github.com/renZyntax/denguedata](https://github.com/renZyntax/denguedata)
- **Bug Tracker:** [https://github.com/renZyntax/denguedata/issues](https://github.com/renZyntax/denguedata/issues)

## Disclaimer

The datasets are provided for educational, research, and informational purposes only, without warranties of accuracy, completeness, or suitability for a particular purpose. They are not a substitute for official epidemiological reports or medical advice.

## License

The code of `denguedata` is released under the **MIT License**. See the [LICENSE](https://github.com/renZyntax/denguedata/blob/main/LICENSE) file for details.

The MIT License does not cover the datasets. Each one keeps the license shown in the table above. If you use a dataset released under CC BY 4.0, credit its original authors.
