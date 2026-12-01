# Machine Learning - MCC NU Course

Repository for the NUMCC Machine Learning track assignments.

## Session 2 - Data Cleaning (Netflix Dataset)

- `NUMCC_Session_02_Netflix_Data_Cleaning.ipynb` - Completed Jupyter notebook with code, outputs, plots, and conclusion.
- `clean_netflix.py` - Standalone Python script with the core data cleaning steps.
- `netflix_titles.csv` - Raw Netflix Movies and TV Shows dataset (`8,807 x 12`).
- `netflix_titles_cleaned.csv` - Cleaned dataset exported after validation (`8,796 x 13`).

### Run locally

```bash
python3 clean_netflix.py
```

## Session 4 - Multiple Linear Regression (Medical Insurance Costs)

- `session-04-linear-regression/NUMCC_S04_Task.ipynb` - Completed assignment notebook (EDA, scatter plots, 80/20 train-test split, `LinearRegression` on `age`, `bmi`, `children`, MAE & R² evaluation).
- `session-04-linear-regression/insurance.csv` - Medical Cost Personal Dataset (`1,338 x 7`).

## Session 5 - Logistic Regression & Naive Bayes (Diabetes Risk Classification)

- `session-05-logistic-naive-bayes/NUMCC_Session_05_Diabetes_Risk_Classification.ipynb` - Binary classification (`high_risk` > 140) on Scikit-Learn's Diabetes dataset (`442 x 10`) comparing `LogisticRegression` and `GaussianNB`, confusion matrices, metrics table, and threshold tuning (`0.50` vs `0.35`).
