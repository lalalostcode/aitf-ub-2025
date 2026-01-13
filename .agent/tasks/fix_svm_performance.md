
# Fix SVM Model Performance (Zero Precision/Recall)

The user is experiencing an issue where the SVM model yields ~84% accuracy but 0.0 Precision, Recall, and F1 Score. This typically happens when the model predicts the majority class ("No" Attrition) for every single data point, failing to identify any positive cases ("Yes" Attrition).

## Root Causes
1. **Unscaled Data**: SVMs are distance-based algorithms. Dataset features like `MonthlyIncome` (range ~2000-20000) dominate features like `JobSatisfaction` (range 1-4). Without scaling (e.g., StandardScaler), the SVM cannot find a proper decision boundary.
2. **Imbalanced Dataset**: The `Attrition` target likely has a breakdown of roughly 84% "No" and 16% "Yes". A naive model that predicts "No" for everything will achieve ~84% accuracy but 0 utility.

## Implementation Plan
1. **Explore Class Distribution**: 
   - Add a cell to check `df['Attrition'].value_counts(normalize=True)` to confirm the baseline accuracy (likely ~84%).
2. **Apply Feature Scaling**:
   - Use `StandardScaler` from `sklearn.preprocessing`.
   - Fit the scaler on `train_X` and transform both `train_X` and `test_X`.
3. **Retrain SVM**:
   - Train the SVM model using the **scaled** data.
   - Re-evaluate metrics.
4. **(Optional) Address Imbalance**:
   - If scaling alone doesn't fix it, set `class_weight='balanced'` in the SVM constructor.

## Expected Result
- Precision, Recall, and F1 Score should becomes non-zero.
- The model will start identifying employees who are likely to leave.
