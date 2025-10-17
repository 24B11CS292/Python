import pandas as pd

# Load the dataset
df = pd.read_csv("your_file.csv")  # Replace with your actual filename

# Drop the specified columns
df.drop(["id", "Unnamed: 0"], axis=1, inplace=True)

# Display statistical summary
df.describe()
