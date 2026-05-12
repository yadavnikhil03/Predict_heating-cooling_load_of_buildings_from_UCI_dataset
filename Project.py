import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

data = pd.read_excel("ENB2012_data.xlsx")
                     
data.columns = [
    "Relative_Compactness",
    "Surface_Area",
    "Wall_Area",
    "Roof_Area",
    "Overall_Height",
    "Orientation",
    "Glazing_Area",
    "Glazing_Area_Distribution",
    "Heating_Load",
    "Cooling_Load"
]

X = data.drop(["Heating_Load", "Cooling_Load"], axis=1)

Y = data[["Heating_Load", "Cooling_Load"]]

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

model.fit(X_train, Y_train)

Y_pred = model.predict(X_test)

y_heat_test = Y_test["Heating_Load"]
y_cool_test = Y_test["Cooling_Load"]

y_heat_pred = Y_pred[:, 0]
y_cool_pred = Y_pred[:, 1]

print("\n========== Dataset Information ==========")
print("Dataset Shape:", data.shape)

print("\n========== Heating Load Results ==========")

heat_mae = mean_absolute_error(y_heat_test, y_heat_pred)
heat_mse = mean_squared_error(y_heat_test, y_heat_pred)
heat_rmse = np.sqrt(heat_mse)
heat_r2 = r2_score(y_heat_test, y_heat_pred)

print("MAE :", round(heat_mae, 2))
print("MSE :", round(heat_mse, 2))
print("RMSE :", round(heat_rmse, 2))
print("R2 Score :", round(heat_r2, 2))

print("\nTraining R2 :", round(
    model.score(X_train, Y_train), 2
))

print("\n========== Cooling Load Results ==========")

cool_mae = mean_absolute_error(y_cool_test, y_cool_pred)
cool_mse = mean_squared_error(y_cool_test, y_cool_pred)
cool_rmse = np.sqrt(cool_mse)
cool_r2 = r2_score(y_cool_test, y_cool_pred)

print("MAE :", round(cool_mae, 2))
print("MSE :", round(cool_mse, 2))
print("RMSE :", round(cool_rmse, 2))
print("R2 Score :", round(cool_r2, 2))

importance = model.feature_importances_

feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": importance
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== Feature Importance ==========")
print(feature_importance)

plt.figure(figsize=(10, 6))

plt.bar(
    feature_importance["Feature"],
    feature_importance["Importance"]
)

plt.xticks(rotation=45)

plt.title("Feature Importance")
plt.xlabel("Features")
plt.ylabel("Importance")

plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 6))

plt.scatter(y_heat_test, y_heat_pred)

plt.xlabel("Actual Heating Load")
plt.ylabel("Predicted Heating Load")

plt.title("Actual vs Predicted Heating Load")

plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 6))

plt.scatter(y_cool_test, y_cool_pred)

plt.xlabel("Actual Cooling Load")
plt.ylabel("Predicted Cooling Load")

plt.title("Actual vs Predicted Cooling Load")

plt.tight_layout()
plt.show()

correlation_matrix = data.corr()

plt.figure(figsize=(10, 8))

plt.imshow(correlation_matrix, cmap="coolwarm")

plt.colorbar()

plt.xticks(
    range(len(correlation_matrix.columns)),
    correlation_matrix.columns,
    rotation=90
)

plt.yticks(
    range(len(correlation_matrix.columns)),
    correlation_matrix.columns
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.show()

sample = pd.DataFrame([{
    "Relative_Compactness": 0.98,
    "Surface_Area": 514.5,
    "Wall_Area": 294.0,
    "Roof_Area": 110.25,
    "Overall_Height": 7.0,
    "Orientation": 2,
    "Glazing_Area": 0.25,
    "Glazing_Area_Distribution": 3
}])

prediction = model.predict(sample)

print("\n========== Prediction ==========")

print(
    "Predicted Heating Load :",
    round(prediction[0][0], 2)
)

print(
    "Predicted Cooling Load :",
    round(prediction[0][1], 2)
)

print("\nProject Completed Successfully!")