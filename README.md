# HR-Analytics-Employee-Attrition-Dashboard

## Overview
This project analyzes employee attrition data to identify patterns and key drivers of employee turnover. It combines exploratory data analysis, SQL queries, and Power BI visualizations to provide actionable insights for HR decision-making.

## Project Structure

```
HR ANALYTICS/
├── README.md                                    # This file
├── Data/
│   ├── HR_Attrition_Cleaned.csv                # Cleaned dataset ready for analysis
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv   # Raw dataset
├── Notebooks/
│   └── 01_eda_cleaning.py                       # Exploratory Data Analysis & Data Cleaning
├── SQL/
│   └── attrition_analysis_queries.sql          # SQL queries for data analysis
├── Power BI/
│   └── [Dashboard files]
└── Screenshots/
    └── [Dashboard screenshots]
```

## Datasets

### HR_Attrition_Cleaned.csv
- **Status**: Processed and cleaned for analysis
- **Use Case**: Primary dataset for visualization and advanced analytics

### WA_Fn-UseC_-HR-Employee-Attrition.csv
- **Status**: Raw data
- **Use Case**: Source data for cleaning and transformation

## Analysis Components

### 1. Exploratory Data Analysis (EDA)
- **File**: `Notebooks/01_eda_cleaning.py`
- **Includes**:
  - Data cleaning and preprocessing
  - Statistical summaries
  - Distribution analysis
  - Correlation analysis
  - Missing value treatment

### 2. SQL Analysis
- **File**: `SQL/attrition_analysis_queries.sql`
- **Includes**:
  - Attrition rate calculations
  - Department-wise analysis
  - Employee demographic breakdown
  - Tenure and salary analysis

### 3. Power BI Dashboard
- **Location**: `Power BI/`
- **Features**:
  - Overall attrition metrics
  - Department and role breakdowns
  - Employee demographics visualization
  - Trend analysis

## Key Metrics
- Total Employees
- Attrition Rate (%)
- Department-wise Attrition
- Average Tenure
- Salary Distribution
- Job Satisfaction Levels

## Getting Started

### Prerequisites
- Python 3.8+
- Pandas, NumPy, Matplotlib, Seaborn
- SQL database (for SQL analysis)
- Power BI Desktop (optional, for dashboard viewing)

### Running the Analysis

1. **Data Cleaning & EDA**:
   ```bash
   python Notebooks/01_eda_cleaning.py
   ```

2. **SQL Queries**:
   - Execute queries in `SQL/attrition_analysis_queries.sql` on your database

3. **Power BI Dashboard**:
   - Open the dashboard files in `Power BI/` directory with Power BI Desktop

## Key Insights
[Add your main findings here after analysis]

## Author
Prajwal RV

## License
MIT License

---
For questions or contributions, please open an issue on GitHub.
