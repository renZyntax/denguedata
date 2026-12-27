# denguedata Documentation

## Welcome

The `denguedata` package provides a curated collection of 27 open dengue datasets for data
analysis, statistical modeling, and epidemiological research. It includes **case counts and
incidence rates, climate and environmental indicators, and clinical records** from countries
in Asia, the Americas, and the Indian Ocean.

The package contains datasets related to weekly dengue cases in northern Peru, transmission
patterns in the municipalities of Brazil, hospital records from Bangladesh, and much more from
[Kaggle](https://www.kaggle.com/), [Mendeley Data](https://data.mendeley.com/), and
[Zenodo](https://zenodo.org/).

### Philosophy

`denguedata` follows the idea of **specialized dataset packages**. Instead of searching through
many pages and file formats, users can go directly to a thematic package where every dataset
is about the same subject.

In the case of `denguedata`, every dataset is **focused on dengue**. It is made for
researchers, epidemiologists, data scientists, statisticians, teachers, and students. Every
dataset has an open license, and the package records its source, its authors, and any changes
made to it.

## Getting Started

### Installation

`denguedata` requires Python 3.8 or higher.

#### From PyPI (Recommended)

The easiest way to install `denguedata` is directly from PyPI:

```bash
pip install denguedata
```

#### From GitHub (Latest Development Version)

To get the latest development version with the newest changes:

```bash
pip install git+https://github.com/renZyntax/denguedata.git
```

### Quick Start Tutorial

#### 1. Import the Package

```python
import denguedata as dd
```

#### 2. List Available Datasets

See all datasets included in the package:

```python
# Get list of all datasets
datasets = dd.list_datasets()
print(datasets)
```

#### 3. Load a Dataset

Load any dataset as a pandas DataFrame:

```python
# Load northern_peru_dengue_weekly
df = dd.load_dataset("northern_peru_dengue_weekly")

# Display first rows
print(df.head())

# Check dataset dimensions
print(f"Shape: {df.shape}")
```

#### 4. Get Dataset Metadata

```python
# Get the source, license, authors, and changes
print(dd.dataset_info("northern_peru_dengue_weekly"))
```

See the [examples](examples.md) to answer questions with the data.

### Basic Concepts

#### Dataset Naming Convention

All dataset names follow the same pattern:

- Lowercase with underscores: `cali_dengue_climate`
- The place first, then the topic, and the period or frequency when needed:
  `usa_dengue_weekly_2014`

The name in the package differs from the original file name. Use `dataset_info` to see both.

#### Datasets Available in `denguedata`

**Bangladesh**

- **bangladesh_dengue**: Survey dataset on dengue fever prevalence and clinical characteristics in the Dhaka region of Bangladesh. ([Kaggle](https://www.kaggle.com/datasets/kawsarahmad/dengue-dataset-bangladesh))
- **bangladesh_dengue_annual**: Annual hospitalised dengue cases, deaths and case fatality rate in Bangladesh (2000–2026, last year partial). ([Kaggle](https://www.kaggle.com/datasets/mrmajharulislam/bangladesh-dengue-and-daily-weather-2000-2026))
- **bangladesh_dengue_monthly**: Monthly hospitalised dengue cases in Bangladesh compiled from DGHS reports (2017–2026). ([Zenodo](https://zenodo.org/records/25099499))
- **bangladesh_dengue_daily**: Daily dengue cases with temperature, rainfall and humidity for the eight divisions of Bangladesh (2022–2025). ([Kaggle](https://www.kaggle.com/datasets/brownsugar297/dengue-and-weather-data-bangladesh-20222025))
- **bangladesh_dengue_division_monthly**: Monthly dengue cases and deaths with climate indicators for the eight divisions of Bangladesh (2020–2025). ([Zenodo](https://zenodo.org/records/25099499))
- **jamalpur_dengue_hematology**: Hematological profiles of 1,523 patients tested for dengue at Jamalpur General Hospital, Bangladesh (2024). ([Mendeley Data](https://data.mendeley.com/datasets/6fsrsk3mb8/2))
- **munshiganj_dengue_clinical**: Clinical and hematological records of 1,018 patients with suspected dengue in Munshiganj, Bangladesh. ([Mendeley Data](https://data.mendeley.com/datasets/673swz9tb4/1))

**Brazil**

- **araguaina_dengue_age_groups**: Probable dengue cases, population and incidence rate by year and age group in Araguaína, Brazil (2016–2026). ([Zenodo](https://zenodo.org/records/25205703))
- **brazil_dengue_microregions**: Annual reported dengue cases, population and incidence rate for 400 Brazilian microregions (2001–2014). ([Zenodo](https://zenodo.org/records/3489428))
- **brazil_dengue_patterns_2010_2019**: Dengue transmission indicators and pattern classification for the 5,570 municipalities of Brazil (2010–2019). ([Zenodo](https://zenodo.org/records/13775186))
- **brazil_dengue_patterns_2020_2022**: Dengue transmission indicators and pattern classification for the 5,570 municipalities of Brazil (2020–2022). ([Zenodo](https://zenodo.org/records/13775186))
- **brazil_dengue_thermal_anomalies**: Dengue incidence, thermal anomalies and population data for 553 Brazilian microregions (2007–2020). ([Zenodo](https://zenodo.org/records/10404907))
- **campinas_dengue_climate**: Monthly confirmed dengue cases with rainfall and temperature in Campinas, Brazil (1998–2014). ([Kaggle](https://www.kaggle.com/datasets/renangomes/dengue-temperatura-e-chuvas-em-campinassp))

**Colombia**

- **cali_dengue_climate**: Monthly dengue incidence with precipitation, humidity and temperature in Cali, Colombia (2015–2021). ([Zenodo](https://zenodo.org/records/11122551))

**Indonesia**

- **central_java_dengue_tuberculosis**: Annual dengue and tuberculosis indicators by regency and city in Central Java, Indonesia (2019–2023). ([Kaggle](https://www.kaggle.com/datasets/neevvv/dengue-and-tuberculosis-dataset-2019-2023))
- **west_java_dengue_annual**: Annual dengue hemorrhagic fever cases with sanitation, housing and health service indicators for the 27 regencies and cities of West Java, Indonesia (2020–2024). ([Zenodo](https://zenodo.org/records/24542567))

**Mexico and the United States**

- **mexico_dengue_incidence**: Annual dengue incidence rates per 100,000 population for the 2,471 municipalities of Mexico (2022–2024). ([Zenodo](https://zenodo.org/records/15336940))
- **usa_dengue_weekly_2014**: Weekly provisional counts of cryptosporidiosis, dengue fever and dengue hemorrhagic fever by reporting area in the United States (2014). ([Kaggle](https://www.kaggle.com/datasets/wadoodali/dengue-fever-diseas-data-of-usa))
- **usa_mexico_dengue_socioeconomic**: Annual dengue cases with socio-economic, demographic and climate indicators by region in Mexico and the United States (2011–2018). ([Zenodo](https://zenodo.org/records/4938810))

**Nepal**

- **nepal_dengue_environment**: Annual dengue cases, incidence and environmental indices for the 77 districts of Nepal (2020–2023). ([Zenodo](https://zenodo.org/records/13626906))

**Peru**

- **northern_peru_dengue_weekly**: Weekly dengue cases with sea surface temperature and local climate for 17 coastal provinces of northern Peru (2000–2025). ([Zenodo](https://zenodo.org/records/25212840))
- **ucayali_dengue_climate**: Monthly confirmed dengue cases with temperature and precipitation in three urban districts of Ucayali, Peru (2018–2023). ([Zenodo](https://zenodo.org/records/22878866))

**Philippines**

- **philippines_dengue**: Regional dataset on recorded dengue cases and deaths in the Philippines (2016–2020). ([Kaggle](https://www.kaggle.com/datasets/vincentgupo/dengue-cases-in-the-philippines))
- **philippines_dengue_incidence**: Monthly dengue cases per 100,000 population by region in the Philippines (2008–2016). ([Kaggle](https://www.kaggle.com/datasets/grosvenpaul/dengue-cases-in-the-philippines))

**Réunion (France)**

- **reunion_dengue_weekly**: Weekly dengue cases in Réunion (2010–2018); Group.1 is the week and Group.2 the year. ([Zenodo](https://zenodo.org/records/3724830))

**Sri Lanka**

- **sri_lanka_dengue_climate**: Monthly dengue cases with temperature, precipitation and humidity by district in Sri Lanka (2019–2021). ([Kaggle](https://www.kaggle.com/datasets/hiruranasinghe/dengue-dataset-with-weather-data-2019-2021))

**Several countries**

- **global_dengue_occurrences**: Geolocated occurrences of dengue cases in 88 countries (2013–2017). ([Zenodo](https://zenodo.org/records/4917614))

Some datasets have partial years, missing values, or rates instead of counts. Read the
[notes on the data](https://github.com/renZyntax/denguedata#notes-on-the-data) before using them.

> **Disclaimer:** The datasets included in `denguedata` are provided strictly for educational,
> research, and informational purposes. For medical advice or public health decisions, always
> consult a qualified health professional or the official health authority.

#### Data Licenses

Each dataset keeps its original license:

- 20 datasets use **CC BY 4.0**, which requires credit to the original authors.
- 7 datasets use **CC0 (Public Domain)**.
- The code of `denguedata` is licensed under the **MIT License**.
