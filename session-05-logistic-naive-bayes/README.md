# Session 05 - Logistic Regression & Naive Bayes (Diabetes Risk Classification)

Classify patients from Scikit-Learn's Diabetes dataset (`442 x 10`) into `high_risk = 1` (`target > 140`) or `0` (`target <= 140`) using `StandardScaler`, `LogisticRegression`, and `GaussianNB`.

## Files
- `NUMCC_Session_05_Diabetes_Risk_Classification.ipynb` - Completed notebook with side-by-side confusion matrices, metrics comparison table, and threshold tuning.

## Results
- `LogisticRegression`: Accuracy `0.742`, Precision `0.714`, Recall `0.795`, F1 `0.753`
- `GaussianNB`: Accuracy `0.742`, Precision `0.723`, Recall `0.773`, F1 `0.747`
- Lowering threshold (`0.50` -> `0.35`): False Negatives `9` -> `7`, Recall `0.795` -> `0.841`
