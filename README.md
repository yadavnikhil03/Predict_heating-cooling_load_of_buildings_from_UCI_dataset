# Predicting Heating and Cooling Load of Buildings

## Overview
This project uses Machine Learning to predict the heating and cooling loads of residential buildings based on their architectural and structural characteristics. By modeling these energy requirements, architects and engineers can design more energy-efficient buildings.

We utilize a **Random Forest Regressor** to predict both Heating Load and Cooling Load simultaneously based on 8 input features.

## Dataset
The dataset used in this project is the **Energy Efficiency Data Set** from the UCI Machine Learning Repository. It comprises 768 samples and 8 features, generated using Ecotect software.

- **Dataset Link:** [Energy Efficiency Dataset - UCI](https://archive.ics.uci.edu/dataset/242/energy+efficiency)

### Input Features:
1. Relative Compactness
2. Surface Area
3. Wall Area
4. Roof Area
5. Overall Height
6. Orientation
7. Glazing Area
8. Glazing Area Distribution

### Target Variables:
- Heating Load (HL)
- Cooling Load (CL)

## Technical Approach
1. **Data Preprocessing**: Loaded the dataset (`ENB2012_data.xlsx`), renamed columns for better readability, and split the data into training (80%) and testing (20%) sets.
2. **Model Selection**: Used a `RandomForestRegressor` with 200 estimators and a max depth of 10. Random forests are robust to overfitting and handle non-linear relationships well, making them ideal for this multivariate regression problem.
3. **Evaluation**: Evaluated the model using Mean Absolute Error (MAE), Mean Squared Error (MSE), Root Mean Squared Error (RMSE), and the R² Score.

## Visualizations

### 1. Feature Importance
This chart illustrates which architectural features have the most significant impact on energy load.
*(Run the script to generate and insert `feature_importance.png` here)*
![Feature Importance](feature_importance.png)

### 2. Actual vs Predicted - Heating Load
*(Run the script to generate and insert `heating_load.png` here)*
![Heating Load](heating_load.png)

### 3. Actual vs Predicted - Cooling Load
*(Run the script to generate and insert `cooling_load.png` here)*
![Cooling Load](cooling_load.png)

### 4. Correlation Heatmap
*(Run the script to generate and insert `correlation_heatmap.png` here)*
![Correlation Heatmap](correlation_heatmap.png)

## Getting Started

### Prerequisites
- Python 3.x
- pandas
- numpy
- matplotlib
- scikit-learn
- openpyxl (to read `.xlsx` files)

### Installation & Execution
1. Clone this repository.
2. Install the required packages: `pip install -r requirements.txt`
3. Run the script: `python Project.py`

## Conclusion
The Random Forest model effectively captures the underlying patterns in the architectural data, providing highly accurate predictions for both heating and cooling loads. High R² scores demonstrate the model's reliability in estimating energy efficiency metrics during the design phase.
