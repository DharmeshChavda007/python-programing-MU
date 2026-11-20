#We successfully created DataFrames from CSV and Excel files using Pandas. This allows us to read, organize, and analyze data easily in Python.

import pandas as pd

# Reading data from CSV file
df_csv = pd.read_csv("students.csv")

print("DataFrame from CSV File:")
print(df_csv)

# Reading data from Excel file
df_excel = pd.read_excel("students.xlsx")

print("\nDataFrame from Excel File:")
print(df_excel)
