import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the housing dataset
df = pd.read_csv("housing.csv")

# Create a regression plot to check correlation between sqft_above and price
sns.regplot(x='sqft_above', y='price', data=df)

# Add labels and title
plt.xlabel("Square Footage Above Ground")
plt.ylabel("House Price")
plt.title("Correlation Between Sqft Above and Price")
plt.show()
