# Messi Goals vs. Age: An ETL Pipeline Study

## Motivation
As a die-hard fan of **FC Barcelona** and **Lionel Messi**, I wanted to combine my passion for football with my first steps in Data Engineering. This project serves as my initial hands-on experience in building a complete ETL pipeline, using the career of the greatest of all time as my primary dataset.

## Project Overview
This project is a small-scale **ETL (Extract, Transform, Load)** pipeline designed to analyze the correlation between Lionel Messi's age and his scoring performance during his career at **FC Barcelona**.

The project demonstrates:
* **Automated Data Extraction** via the Kaggle API.
* **Data Transformation** using Pandas (date parsing, age calculation, and seasonal aggregation).
* **Data Visualization** using Seaborn/Matplotlib to identify career trends.

## ETL Workflow
1. **Extract**: Automatically downloads the latest Messi club goals dataset from Kaggle.
2. **Transform**: 
   * Filters for FC Barcelona goals.
   * Cleans missing assist data.
   * Converts goal dates to player age (Birth: 1987-06-24).
   * Aggregates goals and average age per season.
3. **Load**: 
   * Saves cleaned seasonal stats to `messi_seasonal_stats_clean.csv`.
   * Generates a correlation regression plot: `messi_correlation_analysis.png`.

## Installation & Usage
1. Clone this repository.
2. Place your `kaggle.json` credentials in the root folder or `~/.kaggle/`.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4. Run the pipeline:
   ```bash
   python messi_etl.py

## Findings
The analysis reveals a clear lifecycle in Messi's scoring efficiency at FC Barcelona. 
* **Correlation Result:** The calculated Pearson Correlation Coefficient (approx. 0.53) indicates a strong relationship between maturity and goal output during his peak years.
* **The Peak:** Visualizing the data shows a significant surge in goals between the ages of 22 and 28, where he maintained his highest scoring consistency.
* **Insight:** While his goal volume naturally fluctuated in later years, the data highlights a remarkably long "prime" compared to industry standards for professional athletes.

![Messi Goal Correlation](messi_correlation_analysis.png)