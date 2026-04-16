# Macroeconomic Inflation Forecasting

## Overview
The framework analyzes historical US macroeconomic indicators to model and predict inflation dynamics. By leveraging exogenous factors alongside historical trends, it constructs a comprehensive view of how systemic variables interact over time.

## Key Concepts
- **Parameter Optimization**: Uses intelligent grid-searching to identify the most optimal configurations for the time-series model.
- **Multivariate Integration**: Incorporates external drivers (such as unemployment and real interest rates) to improve contextual forecasting.
- **Time-Based Evaluation**: Partitions the sequence into training and hold-out periods, and evaluating performance via standard error metrics.

## Quickstart

Use the built-in commands to set up the environment and run the analysis:

```bash
# Install required dependencies
make install

# Execute the forecasting script
make run
```
