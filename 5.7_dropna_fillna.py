#Write a program to handle missing data using drop na and fill na methods.
import pandas as pd

# Creating a DataFrame with missing values
data = {
    'Name': ['Rahul', 'Amit', 'Priya', 'Raj'],
    'Age': [20, None, 19, 21],
    'Marks': [85, 90, None, 75]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Removing rows containing missing values
df_drop = df.dropna()

print("\nDataFrame after dropna():")
print(df_drop)

# Filling missing values with 0
df_fill = df.fillna(0)

print("\nDataFrame after fillna():")
print(df_fill)
