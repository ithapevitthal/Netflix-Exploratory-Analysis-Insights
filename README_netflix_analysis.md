# Netflix Titles Dataset – Exploratory Analysis & Insights

## Overview
This project explores the Netflix Titles dataset (Kaggle) and identifies trends in content production, genres, and country-level origin.

## Task Flow
1. Data Understanding & Cleaning
   - Convert `date_added` to datetime.
   - Fill missing values in `director` and `cast`.
   - Create `release_decade` and `is_movie` features.
2. Feature Engineering
   - Extract `release_year`, `content_type`, top countries, and genre breakdown.
3. Visualization & Insights
   - Pie chart: Movie vs TV Shows.
   - Line plot: content released per year.
   - Barplot: top 10 genres.
   - Heatmap: top countries vs content volume.
4. Trend Prediction (bonus)
   - Linear regression forecast for 2023/2024 content counts.

## Deliverables
- `netflix_titles_analysis.ipynb`: Notebook with code and visualizations.
- `netflix_titles_analysis_report.pdf`: PDF summary of analysis (can be produced via nbconvert or script).

## How to Run
1. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn reportlab
   ```
2. Execute notebook:
   ```bash
   jupyter notebook netflix_titles_analysis.ipynb
   ```
3. Export to PDF manually (if Pandoc installed):
   ```bash
   jupyter nbconvert --to pdf netflix_titles_analysis.ipynb
   ```

## What it Teaches
- Handling datetime objects and missing data.
- Multi-label string parsing and exploding for genre/country counts.
- Groupby, value_counts, and aggregation for insights.
- Visualization techniques for categorical and time-series trends.
- Simple trend forecasting with linear regression.

## Next Steps
- Compare with Telecom Churn analysis for cross-domain insights.
- Build a Streamlit dashboard for interactive exploration.
- Use classification/regression on target variable (e.g., `rating` or prediction of content type).