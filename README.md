# Machine Learning - NUMCC Course

Coursework and practical assignments for the **Nile University Campus Club (NUMCC)** Machine Learning track by **Remon Saeed**.

## Sessions Overview

| Session | Topic | Dataset | Key Result | Notebook |
|---|---|---|---|---|
| Session 02 | Data Cleaning & Preprocessing | Netflix Movies & TV Shows (`8,807 x 12`) | Cleaned to `8,796 x 13` (0 nulls, 0 duplicates) | [View Notebook](session-02-data-cleaning/NUMCC_Session_02_Netflix_Data_Cleaning.ipynb) |
| Session 04 | Multiple Linear Regression | Medical Insurance Costs (`1,338 x 7`) | Test `MAE: 9620.93`, `R²: 0.137` | [View Notebook](session-04-linear-regression/NUMCC_S04_Task.ipynb) |
| Session 05 | Logistic Regression & Naive Bayes | Diabetes Risk Classification (`442 x 10`) | `Accuracy: 0.742`, `F1: 0.753`, Recall `0.795 -> 0.841` at `0.35` | [View Notebook](session-05-logistic-naive-bayes/NUMCC_Session_05_Diabetes_Risk_Classification.ipynb) |

## Repository Structure

```text
machine-learning-mcc-nu-course/
├── .gitignore
├── README.md
├── requirements.txt
├── session-02-data-cleaning/
│   ├── README.md
│   ├── NUMCC_Session_02_Netflix_Data_Cleaning.ipynb
│   ├── clean_netflix.py
│   ├── netflix_titles.csv
│   └── netflix_titles_cleaned.csv
├── session-04-linear-regression/
│   ├── README.md
│   ├── NUMCC_S04_Task.ipynb
│   └── insurance.csv
└── session-05-logistic-naive-bayes/
    ├── README.md
    └── NUMCC_Session_05_Diabetes_Risk_Classification.ipynb
```

## Getting Started

```bash
git clone https://github.com/remonttb-ops/machine-learning-mcc-nu-course.git
cd machine-learning-mcc-nu-course
pip install -r requirements.txt
jupyter notebook
```
