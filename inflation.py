import pandas as pd
import numpy as np
import statsmodels.api as sm
import pmdarima as pm
from sklearn.metrics import mean_absolute_error

# ==========================================
# 1. Load Real-World Data
# ==========================================
# We use the US Macroeconomic dataset (1959 - 2009)
print("Loading US Macroeconomic Data...")
macro_data = sm.datasets.macrodata.load_pandas().data

# Create a proper time-series index from Year and Quarter
index = pd.period_range(
    start=f"{int(macro_data['year'].iloc[0])}Q{int(macro_data['quarter'].iloc[0])}",
    periods=len(macro_data), 
    freq='Q'
)
macro_data.index = index

# Target (y): Inflation rate
# Exogenous (X): Unemployment rate and Real Interest Rate
y = macro_data['infl']
X = macro_data[['unemp', 'realint']]

# ==========================================
# 2. Train / Test Split (Time-Based)
# ==========================================
# We will hold out the last 4 years (16 quarters) for testing
test_steps = 16
y_train, y_test = y.iloc[:-test_steps], y.iloc[-test_steps:]
X_train, X_test = X.iloc[:-test_steps], X.iloc[-test_steps:]

print(f"Training periods: {len(y_train)} | Testing periods: {len(y_test)}")

# ==========================================
# 3. Fit Auto-ARIMAX
# ==========================================
print("\nFitting ARIMAX Model (Optimizing AIC)...")
# pmdarima automatically handles the Augmented Dickey-Fuller tests for stationarity 
# to find the optimal 'd' (differencing) parameter.
model = pm.auto_arima(
    y=y_train, 
    X=X_train,
    start_p=1, start_q=1,
    max_p=4, max_q=4,
    d=None,           # Let the algorithm determine 'd' based on stationarity tests
    seasonal=False,   # Macro inflation here doesn't have strict quarterly seasonality 
    stepwise=True,    # Uses the Hyndman-Khandakar algorithm for fast searching
    suppress_warnings=True,
    trace=True        # Prints the grid search progress
)

# ==========================================
# 4. Expert Diagnostics
# ==========================================
print("\n--- Model Summary ---")
print(model.summary())

# ==========================================
# 5. Forecasting on Unseen Data
# ==========================================
# To predict the test period, we provide the exogenous variables of the test period
predictions = model.predict(n_periods=test_steps, X=X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(np.mean((predictions - y_test)**2))

print("\n--- Final Performance ---")
print(f"Mean Absolute Error (MAE): {mae:.2f}%")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}%")