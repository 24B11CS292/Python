import pandas as pd

# Load your dataset
df = pd.read_csv("your_file.csv")  # Replace with your actual file name

# Display original data types
print("Original Data Types:\n")
print(df.dtypes)

# Map pandas dtypes to Python types
print("\nMapped to Python Types:\n")
for column in df.columns:
    dtype = df[column].dtype
    if pd.api.types.is_integer_dtype(dtype):
        py_type = "int"
    elif pd.api.types.is_float_dtype(dtype):
        py_type = "float"
    elif pd.api.types.is_bool_dtype(dtype):
        py_type = "bool"
    elif pd.api.types.is_string_dtype(dtype):
        py_type = "str"
    elif pd.api.types.is_object_dtype(dtype):
        py_type = "object (likely str or mixed types)"
    elif pd.api.types.is_datetime64_any_dtype(dtype):
        py_type = "datetime"
    else:
        py_type = "unknown"
    print(f"{column}: {py_type}")
