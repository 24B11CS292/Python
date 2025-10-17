import pandas as pd

# Load the housing dataset
df = pd.read_csv("housing.csv")

# Count unique floor values and convert to DataFrame
floor_counts_df = df['floors'].value_counts().to_frame(name='Count')

# Display the result
print(floor_counts_df)
