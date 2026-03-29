from sklearn.metrics import mean_squared_error, mean_absolute_error

# Actual values
y_true = [3, -0.5, 2, 7]

# Predicted values
y_pred = [2.5, 0.0, 2, 8]

# Calculate MAE
mae = mean_absolute_error(y_true, y_pred)

# Calculate MSE
mse = mean_squared_error(y_true, y_pred)

# Display results
print("Mean Absolute Error (MAE):", mae)
print("Mean Squared Error (MSE):", mse)