import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the dataset
df = pd.read_csv("housing.csv")

# Select the features and target
features = ["floors", "waterfront", "lat", "bedrooms", "sqft_basement",
            "view", "bathrooms", "sqft_living15", "sqft_above", "grade", "sqft_living"]
X = df[features]
y = df["price"]

# Fit the linear regression model
model = LinearRegression()
model.fit(X, y)

# Predict and calculate R²
y_pred = model.predict(X)
r2 = r2_score(y, y_pred)
print("R² Score:", r2)
