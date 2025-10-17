import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the dataset
df = pd.read_csv("housing.csv")

# Prepare the feature and target
X = df[['sqft_living']]
y = df['price']

# Fit the linear regression model
model = LinearRegression()
model.fit(X, y)

# Predict the prices
y_pred = model.predict(X)

# Calculate R² score
r2 = r2_score(y, y_pred)
print("R² Score:", r2)
