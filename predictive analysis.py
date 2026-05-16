# Predictive Analysis using Linear Regression

from sklearn.linear_model import LinearRegression
import numpy as np

# Input data
# Advertising Cost
x = np.array([10, 20, 30, 40, 50]).reshape(-1, 1)

# Sales
y = np.array([15, 25, 35, 45, 55])

# Create model
model = LinearRegression()

# Train model
model.fit(x, y)

# Predict future sales
new_value = np.array([[60]])

prediction = model.predict(new_value)

# Output
print("Predicted Sales:", prediction[0])