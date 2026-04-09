"""
Quick Reference: Classification vs Regression for Your Project

Your labs used CLASSIFICATION (predicting categories: 0 or 1)
Your project uses REGRESSION (predicting continuous values: vote swing %)

============================================================
KEY DIFFERENCES
============================================================

1. MODEL NAMES
--------------
Classification              →  Regression
----------------------------------------------------------
RandomForestClassifier      →  RandomForestRegressor
DecisionTreeClassifier      →  DecisionTreeRegressor
KNeighborsClassifier        →  KNeighborsRegressor
StackingClassifier          →  StackingRegressor
MLPClassifier               →  Use Keras Sequential with no output activation

2. METRICS
----------
Classification              →  Regression
----------------------------------------------------------
accuracy_score              →  mean_absolute_error (MAE)
precision_score             →  mean_squared_error (MSE)
recall_score                →  r2_score (R²)
f1_score                    →  root_mean_squared_error (RMSE)
confusion_matrix            →  residual plots

3. NEURAL NETWORK OUTPUT LAYER
-------------------------------
Classification:
    Dense(1, activation='sigmoid')  # Binary classification
    loss='binary_crossentropy'

Regression:
    Dense(1)  # No activation for continuous output
    loss='mean_absolute_error'  # or 'mse'

4. SCIKIT-LEARN IMPORTS
-----------------------
# Classification (Labs)
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score

# Regression (Your Project)
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

============================================================
EXAMPLE CODE COMPARISON
============================================================

CLASSIFICATION (Lab 2):
----------------------
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

model = RandomForestClassifier(n_estimators=100, random_state=0)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)


REGRESSION (Your Project):
--------------------------
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

model = RandomForestRegressor(n_estimators=100, random_state=0)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

============================================================
HYPERPARAMETERS (MOSTLY THE SAME!)
============================================================

Both Classification and Regression versions share the same parameters:

RandomForest:
- n_estimators: number of trees
- max_depth: maximum tree depth
- min_samples_split: minimum samples to split
- random_state: for reproducibility

Decision Tree:
- max_depth: maximum tree depth
- min_samples_split: minimum samples to split
- random_state: for reproducibility

============================================================
YOUR PROJECT TARGET
============================================================

Goal: Predict vote swing (continuous value)
Metric: MAE < 5% (0.05)
Best Models: Random Forest Regressor, Ridge Regression

Implementation:
1. Use RandomForestRegressor (not Classifier)
2. Evaluate with mean_absolute_error (not accuracy)
3. For neural networks: Dense(1) with no activation
4. Everything else works the same way!
"""

if __name__ == "__main__":
    print(__doc__)
