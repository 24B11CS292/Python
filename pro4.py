import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the housing dataset
df = pd.read_csv("housing.csv")

# Create a boxplot to compare price outliers based on waterfront view
sns.boxplot(x='waterfront', y='price', data=df)

# Add labels and title
plt.xlabel("Waterfront View (0 = No, 1 = Yes)")
plt.ylabel("House Price")
plt.title("Price Distribution Based on Waterfront View")
plt.show()
