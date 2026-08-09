# 📊 Data Science & Analytics Projects

A collection of **five Python-based data science and analytics projects** covering numerical computing, demographic analysis, healthcare data visualization, time-series analysis, and environmental data modeling.

The projects demonstrate practical use of the Python data-science ecosystem, including **NumPy, Pandas, Matplotlib, Seaborn, SciPy, and Jupyter Notebook**.

---

## 📚 Projects

| # | Project                              | Domain              | Main Focus                                                     |
| - | ------------------------------------ | ------------------- | -------------------------------------------------------------- |
| 1 | **Matrix Statistics Calculator**     | Numerical Computing | Matrix transformations and descriptive statistics              |
| 2 | **Demographic Data Analyzer**        | Demographics        | Census data analysis and statistical summaries                 |
| 3 | **Medical Data Visualizer**          | Healthcare          | Clinical data cleaning, feature engineering, and visualization |
| 4 | **Page View Time Series Visualizer** | Web Analytics       | Trend, seasonality, and traffic analysis                       |
| 5 | **Sea Level Predictor**              | Climate Science     | Linear regression and sea-level forecasting                    |

---

# 🔬 Project Details

## 1. Matrix Statistics Calculator

**Directory:** `matrix_statistics_calculator`

A NumPy-based project that calculates descriptive statistics from a **3×3 matrix**.

### What It Does

Given nine numerical values, the project reshapes them into a 3×3 NumPy array and calculates:

* Mean
* Variance
* Standard deviation
* Maximum
* Minimum
* Sum

Statistics are calculated across:

* Columns
* Rows
* The flattened matrix

### Example

```python
calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
```

The function returns a dictionary containing the calculated statistics.

### Technologies

* Python
* NumPy
* unittest

### Run

```bash
cd matrix_statistics_calculator
python main.py
```

### Structure

```text
matrix_statistics_calculator/
├── src/
│   └── mean_var_std.py
├── main.py
├── test_module.py
└── requirements.txt
```

---

# 2. Demographic Data Analyzer

**Directory:** `demographic_data_analyser`

A Pandas-based project that analyzes demographic and socioeconomic information from the **1994 US Census dataset**.

### Analysis Performed

The project answers questions related to:

* Race distribution
* Average age of males
* Bachelor's degree attainment
* Education and income relationships
* Weekly working hours
* High-income population by country
* Occupations among high earners
* Age-group distribution

### Example Insights

The analysis examines relationships between:

```text
Education
     ↓
Income
     ↓
Occupation
     ↓
Geographic Distribution
```

It also categorizes individuals into:

* Young — under 30
* Middle-aged — 30–59
* Senior — 60+

### Technologies

* Python
* Pandas
* NumPy
* unittest

### Run

```bash
cd demographic_data_analyser
python main.py
```

### Structure

```text
demographic_data_analyser/
├── src/
│   └── demographic_data_analyzer.py
├── dataset.csv
├── main.py
├── test_module.py
└── requirements.txt
```

---

# 3. Medical Examination Data Visualizer

**Directory:** `medical_data_visualizer`

A healthcare data-analysis project using **70,000 medical examination records** to explore factors associated with cardiovascular disease.

### Data Processing

The project performs several preprocessing and feature-engineering operations.

#### BMI Calculation

Body Mass Index is calculated from height and weight, followed by the creation of an `overweight` feature.

```text
Height + Weight
      ↓
     BMI
      ↓
Overweight Classification
```

#### Data Normalization

The `cholesterol` and `gluc` variables are normalized into binary categories representing normal and elevated values.

#### Data Cleaning

Invalid blood-pressure records and height/weight outliers are removed before visualization.

### Visualizations

#### Categorical Analysis

A Seaborn categorical plot compares health-related features between individuals with and without cardiovascular disease.

Output:

```text
catplot_output.png
```

#### Correlation Analysis

A masked correlation heatmap examines relationships between clinical variables.

Output:

```text
heatmap_output.png
```

### Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

### Run

```bash
cd medical_data_visualizer
python main.py
```

### Structure

```text
medical_data_visualizer/
├── medical_data_visualizer.py
├── medical_examination.csv
├── main.py
├── analysis.ipynb
├── catplot_output.png
└── heatmap_output.png
```

---

# 4. Page View Time Series Visualizer

**Directory:** `page_view_time_series_visualizer`

A time-series analysis project that examines daily page-view traffic from the **freeCodeCamp forum between May 2016 and December 2019**.

### Data Processing

The project performs:

* Quantile-based outlier removal
* Date parsing
* Year and month extraction
* Time-series aggregation

Values outside the **2.5th and 97.5th percentiles** are removed to reduce the influence of extreme traffic spikes.

### Visualizations

#### Daily Traffic

A line plot displays the overall page-view trajectory.

```text
line_plot.png
```

#### Yearly & Monthly Analysis

A grouped bar chart compares average monthly page views across years.

```text
bar_plot.png
```

#### Trend & Seasonality

Box plots are used to examine yearly growth and monthly seasonal patterns.

```text
box_plot.png
```

### Technologies

* Python
* Pandas
* Matplotlib
* Seaborn

### Run

```bash
cd page_view_time_series_visualizer
python main.py
```

### Structure

```text
page_view_time_series_visualizer/
├── time_series_visualizer.py
├── data.csv
├── main.py
├── analysis.ipynb
├── line_plot.png
├── bar_plot.png
└── box_plot.png
```

---

# 5. Global Sea Level Predictor

**Directory:** `sea_level_predictor`

A statistical modeling project that analyzes historical global sea-level measurements and uses **linear regression** to project future sea-level trends.

### Dataset

The project uses the `epa-sea-level.csv` dataset containing global sea-level measurements beginning in **1880**.

### Analysis Pipeline

```text
Historical Sea-Level Data
          ↓
     Scatter Analysis
          ↓
   Linear Regression
          ↓
 Historical Trendline
          ↓
  Projection to 2050
```

### Regression Models

Two linear regression models are created:

**Historical Model**

Uses the complete historical dataset to estimate the long-term trend.

**Modern Model**

Uses data from **2000 onward** to examine the more recent trend and project it toward 2050.

The models use `scipy.stats.linregress`.

### Technologies

* Python
* Pandas
* SciPy
* Matplotlib
* Jupyter Notebook

### Run

Open the notebook:

```bash
cd sea_level_predictor
jupyter notebook sea_level_predictor.ipynb
```

---

# 🧰 Technology Stack

## Core Python Stack

| Technology           | Purpose                             |
| -------------------- | ----------------------------------- |
| **Python**           | Programming language                |
| **NumPy**            | Numerical computing                 |
| **Pandas**           | Data manipulation and analysis      |
| **Matplotlib**       | Data visualization                  |
| **Seaborn**          | Statistical visualization           |
| **SciPy**            | Statistical analysis and regression |
| **Jupyter Notebook** | Interactive analysis                |

## Testing

* `unittest`
* `pytest`

---

# 📁 Repository Structure

```text
data_science_and_analytics/
│
├── matrix_statistics_calculator/
│   ├── src/
│   │   └── mean_var_std.py
│   ├── main.py
│   ├── test_module.py
│   └── requirements.txt
│
├── demographic_data_analyser/
│   ├── src/
│   │   └── demographic_data_analyzer.py
│   ├── dataset.csv
│   ├── main.py
│   ├── test_module.py
│   └── requirements.txt
│
├── medical_data_visualizer/
│   ├── medical_data_visualizer.py
│   ├── medical_examination.csv
│   ├── main.py
│   ├── analysis.ipynb
│   ├── catplot_output.png
│   └── heatmap_output.png
│
├── page_view_time_series_visualizer/
│   ├── time_series_visualizer.py
│   ├── data.csv
│   ├── main.py
│   ├── analysis.ipynb
│   ├── line_plot.png
│   ├── bar_plot.png
│   └── box_plot.png
│
└── sea_level_predictor/
    ├── sea_level_predictor.ipynb
    └── epa-sea-level.csv
```

---

# 🚀 Getting Started

## Prerequisites

* Python 3.8+
* pip
* Jupyter Notebook *(required for notebook-based projects)*

## Clone the Repository

```bash
git clone https://github.com/mhishaambinsaghir-tech/data_science_and_analytics.git
cd data_science_and_analytics
```

## Create a Virtual Environment

### Windows

```bash
python -m venv venv
.\venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

Each project contains its own `requirements.txt`.

For example:

```bash
pip install -r demographic_data_analyser/requirements.txt
```

Then navigate to the desired project and run its `main.py` file or Jupyter Notebook.

---

# 🧪 Testing

The repository includes test modules for selected projects.

For example:

```bash
cd matrix_statistics_calculator
python -m unittest test_module.py
```

For the demographic analyzer:

```bash
cd demographic_data_analyser
python -m unittest test_module.py
```

---

# 🎓 What This Repository Demonstrates

This collection demonstrates practical experience with several stages of a typical data-analysis workflow:

```text
Raw Data
   ↓
Data Cleaning
   ↓
Data Transformation
   ↓
Feature Engineering
   ↓
Statistical Analysis
   ↓
Visualization
   ↓
Modeling / Prediction
   ↓
Insights
```

Across the five projects, the repository covers:

* Numerical computation
* Data cleaning
* Data transformation
* Statistical analysis
* Feature engineering
* Exploratory data analysis
* Data visualization
* Time-series analysis
* Correlation analysis
* Linear regression
* Data-driven prediction
* Unit testing

---

# 📜 License & Acknowledgments

This repository is released under the **MIT License**.

### Dataset / Learning Sources

The projects use datasets and problem definitions associated with:

* US Census data
* freeCodeCamp's Data Analysis with Python curriculum
* EPA global sea-level data

---

## 👤 Author

**Muhammad Hisham**

AI & Software Developer

[GitHub](https://github.com/mhishaambinsaghir-tech)
