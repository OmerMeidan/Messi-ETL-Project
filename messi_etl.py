import pandas as pd
import kaggle
import matplotlib.pyplot as plt
import seaborn as sns


def extract_data(dataset_name):
    """
    Extract: Authenticate with Kaggle and download the dataset.
    """
    kaggle.api.authenticate()
    kaggle.api.dataset_download_files(dataset_name, path='.', unzip=True)
    return pd.read_csv('data.csv')


def transform_data(df):
    """
    Transform: Clean columns, filter for Barca, and calculate age/stats.
    """
    # Standardize column names and club strings
    df.columns = df.columns.str.strip()
    df['Club'] = df['Club'].str.upper()

    # Filter for FC Barcelona and create a copy to avoid warnings
    barca_df = df[df['Club'] == 'FC BARCELONA'].copy()

    # Convert dates and calculate Messi's age at the time of each goal
    barca_df['Date'] = pd.to_datetime(barca_df['Date'], format='mixed', dayfirst=True)
    messi_birth_date = pd.to_datetime('1987-06-24')
    barca_df['Age_at_Goal'] = (barca_df['Date'] - messi_birth_date).dt.days / 365.25

    # Handle missing values in assists
    barca_df['Goal_assist'] = barca_df['Goal_assist'].fillna("No Assister")

    # Aggregate data by season to get goal counts and average age
    season_summary = barca_df.groupby('Season').agg(
        goals_count=('Season', 'size'),
        avg_age=('Age_at_Goal', 'mean')
    ).reset_index()

    return season_summary


def load_to_csv(stats, filename):
    """
    Load: Save the processed seasonal statistics to a clean CSV file.
    """
    stats.to_csv(filename, index=False)
    print(f"Data successfully loaded to '{filename}'")


def visualize_correlation(stats):
    """
    Visualize: Create a regression plot and save the output as an image.
    """
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))

    # Calculate correlation for the title
    corr_val = stats['avg_age'].corr(stats['goals_count'])

    # Draw scatter plot with a regression line
    sns.regplot(data=stats, x='avg_age', y='goals_count',
                scatter_kws={'s': 100, 'color': 'blue'},
                line_kws={'color': 'red'})

    plt.title(f"Correlation: Messi's Age vs Goals (Barca)\nCorrelation Coeff: {corr_val:.2f}", fontsize=14)
    plt.xlabel('Average Age in Season')
    plt.ylabel('Total Goals')

    plt.tight_layout()
    plt.savefig('messi_correlation_analysis.png')
    plt.show()


def main():
    """
    Main execution flow.
    """
    DATASET = 'azminetoushikwasi/-lionel-messi-all-club-goals'
    OUTPUT_FILE = 'messi_seasonal_stats_clean.csv'

    # Execute ETL Pipeline
    raw_data = extract_data(DATASET)  # 1. Extract
    processed_stats = transform_data(raw_data)  # 2. Transform
    load_to_csv(processed_stats, OUTPUT_FILE)  # 3. Load (CSV)
    visualize_correlation(processed_stats)  # 4. Visualize

    print("ETL Process Complete.")


if __name__ == "__main__":
    main()