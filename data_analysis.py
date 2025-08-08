import pandas as pd
import matplotlib.pyplot as plt

# --- 1. THIS CODE MUST BE AT THE TOP TO CREATE THE FILE ---
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Mouse', 'Keyboard'],
    'Region': ['North', 'North', 'North', 'South', 'South', 'South', 'East', 'East', 'East'],
    'Sales': [1200, 25, 75, 1100, 30, 80, 1300, 20, 70]
}
df_sample = pd.DataFrame(data)
df_sample.to_csv('sample_sales_data.csv', index=False)


# --- 2. The rest of the code that reads and analyzes the file ---
print("--- Code Examples for Interview Questions ---")

# 1. For-loop example
print("1. For-loop example:")
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    print(number)

# 2. Dictionary example
print("\n2. Dictionary example:")
student_grades = {'Alice': 95, 'Bob': 88, 'Charlie': 92}
print(student_grades)
print(f"Alice's grade is: {student_grades['Alice']}")

# 3. Read a CSV file
print("\n3. Reading a CSV file:")
df = pd.read_csv('sample_sales_data.csv')
print(df.head())

# 4. `groupby()` example
print("\n4. `groupby()` example:")
sales_by_region = df.groupby('Region')['Sales'].sum()
print(sales_by_region)

# 5. Filter rows
print("\n5. Filtering rows:")
high_sales = df[df['Sales'] > 1000]
print(high_sales)

# 6. `loc[]` and `iloc[]` difference
print("\n6. `loc[]` and `iloc[]`:")
print("Using `loc[]`:")
print(df.loc[df['Product'] == 'Laptop'])
print("\nUsing `iloc[]`:")
print(df.iloc[:3])

# 7. `.head()` example
print("\n7. `.head()` example:")
print(df.head(3))

# 8. Create a bar chart
print("\n8. Creating a bar chart:")
sales_by_product = df.groupby('Product')['Sales'].sum()
plt.figure(figsize=(8, 5))
sales_by_product.plot(kind='bar')
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('sales_by_product_interview_chart.png')
print("Bar chart saved as 'sales_by_product_interview_chart.png'")

# 9. Display all columns
print("\n9. Display all columns:")
pd.set_option('display.max_columns', None)
print("Option to display all columns has been set.")

# 10. `NaN` example
print("\n10. `NaN` example:")
df_with_nan = pd.DataFrame({'A': [1, 2, pd.NA], 'B': [4, 5, 6]})
print(df_with_nan)