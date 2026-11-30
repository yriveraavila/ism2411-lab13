
# Exercise 1

import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print("First 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

# Exercise 2

south = df[df['region'] == 'South']

print("\nExercise 2: South Region")
print("Number of South orders:")
print(len(south))

print("\nFirst 5 South orders:")
print(south.head())