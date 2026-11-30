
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

# Exercise 3: Top 5 by revenue

top_revenue = df.sort_values('revenue', ascending=False).head(5)

print("\nExercise 3: Top 5 Orders by Revenue")
print(top_revenue)

# Exercise 4: Two-condition filter

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nExercise 4: South Region Orders with Revenue Over $1000")
print("Number of orders:")
print(len(big_south))

print("\nFirst 5 orders:")
print(big_south.head())

# Exercise 5: A new column

df['per_unit'] = df['revenue'] / df['quantity']

print("\nExercise 5: DataFrame with Per-Unit Price")
print(df.head())

print("\nAverage Per-Unit Price:")
print(df['per_unit'].mean())

# Exercise 6: Unique values

print("\nExercise 6: Unique Regions")
print(df['region'].unique())

print("\nNumber of Orders per Region:")
print(df['region'].value_counts())

# Exercise 7: Select Columns

sales_subset = df[['region', 'product', 'revenue']]

print("\nExercise 7: Selected Columns")
print(sales_subset.head())

print("\nShape of the New DataFrame:")
print(sales_subset.shape)

# Exercise 8: Save DataFrame

df.to_csv('data/explored.csv', index=False)

print("\nExercise 8: File saved successfully!")
