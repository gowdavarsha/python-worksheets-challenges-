import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler


def q(n):
    print(f"\n--- Q{n} ---")


#THEORY

# Q1: What are the main steps of a data processing pipeline?
# Answer: Collection, cleaning, transformation, integration, analysis, visualization and storage.

# Q2: Which library would you use to clean and analyze tabular data?
# Answer: Pandas (or Polars for very large data).

# Q3: How would you deal with missing values in a dataset?
# Answer: Remove the rows with dropna(), or fill the gaps with fillna() using a value such as 0 or the column mean. Always check with isnull().sum() first.

# Q4: What is the difference between data transformation and data integration?
# Answer: Transformation changes the format or values of one dataset (scaling, encoding, parsing dates, new columns). Integration combines data from several sources into one (merge, concat, join).


#1. DATA COLLECTION

# Q5: Read a Text File
# Sample Input: sample.txt with the lines "apple", "banana", "cherry"
# Sample Output:
# apple
# banana
# cherry
q(5)
with open("sample.txt", "w") as file:
    file.write("apple\nbanana\ncherry\n")
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())

# Q6: Read a CSV File into a DataFrame
# Sample Input: products.csv with "Item,Price", "Pen,10", "Book,200"
# Sample Output:
#    Item  Price
# 0   Pen     10
# 1  Book    200
q(6)
with open("products.csv", "w") as file:
    file.write("Item,Price\nPen,10\nBook,200\n")
df = pd.read_csv("products.csv")
print(df)


#2. DATA CLEANING

# Q7: Remove Duplicate Rows
# Sample Input: {"Name": ["Ann", "Bob", "Ann"], "City": ["Pune", "Delhi", "Pune"]}
# Sample Output:
#   Name   City
# 0  Ann   Pune
# 1  Bob  Delhi
q(7)
df = pd.DataFrame({"Name": ["Ann", "Bob", "Ann"], "City": ["Pune", "Delhi", "Pune"]})
print(df.drop_duplicates())

# Q8: Fill Missing Values
# Sample Input: {"Marks": [80, None, 60]}
# Sample Output:
#    Marks
# 0   80.0
# 1    0.0
# 2   60.0
q(8)
df = pd.DataFrame({"Marks": [80, None, 60]})
print(df.fillna(0))

# Q9: Drop Rows with Missing Values
# Sample Input: {"Name": ["Ann", "Bob", None], "Age": [25, None, 30]}
# Sample Output:
#   Name   Age
# 0  Ann  25.0
q(9)
df = pd.DataFrame({"Name": ["Ann", "Bob", None], "Age": [25, None, 30]})
print(df.dropna())

# Q10: Change a Column's Data Type
# Sample Input: {"Age": ["25", "30", "35"]}
# Sample Output:
# 0    25
# 1    30
# 2    35
# Name: Age, dtype: int64
q(10)
df = pd.DataFrame({"Age": ["25", "30", "35"]})
df["Age"] = df["Age"].astype(int)
print(df["Age"])

# Q11: Remove Extra Spaces from Text
# Sample Input: {"Name": ["  Ann ", "Bob  ", " Cara"]}
# Sample Output:
# 0     Ann
# 1     Bob
# 2    Cara
# Name: Name, dtype: object  (newer Pandas shows str)
q(11)
df = pd.DataFrame({"Name": ["  Ann ", "Bob  ", " Cara"]})
df["Name"] = df["Name"].str.strip()
print(df["Name"])

# Q12: Check Missing Values and Data Types
# Sample Input: {"Name": ["Ann", None], "Age": [25, 30]}
# Sample Output:
# Name    1
# Age     0
# dtype: int64
# Name    object  (newer Pandas shows str)
# Age      int64
# dtype: object
q(12)
df = pd.DataFrame({"Name": ["Ann", None], "Age": [25, 30]})
print(df.isnull().sum())
print(df.dtypes)


#3. DATA TRANSFORMATION

# Q13: Scale Numbers with StandardScaler
# Sample Input: {"Marks": [10, 20, 30, 40, 50]}
# Sample Output:
#    Marks  Scaled
# 0     10   -1.41
# 1     20   -0.71
# 2     30    0.00
# 3     40    0.71
# 4     50    1.41
q(13)
df = pd.DataFrame({"Marks": [10, 20, 30, 40, 50]})
scaler = StandardScaler()
df["Scaled"] = scaler.fit_transform(df[["Marks"]])
print(df.round(2))

# Q14: Encode Categories with get_dummies
# Sample Input: {"Color": ["Red", "Blue", "Red"]}
# Sample Output:
#    Blue  Red
# 0     0    1
# 1     1    0
# 2     0    1
q(14)
df = pd.DataFrame({"Color": ["Red", "Blue", "Red"]})
print(pd.get_dummies(df["Color"], dtype=int))

# Q15: Encode Categories with LabelEncoder
# Sample Input: animals = ["cat", "dog", "cat", "bird"]
# Sample Output:
# [1 2 1 0]
# ['bird' 'cat' 'dog']
q(15)
animals = ["cat", "dog", "cat", "bird"]
encoder = LabelEncoder()
print(encoder.fit_transform(animals))
print(encoder.classes_)

# Q16: Parse Dates
# Sample Input: {"Date": ["2025-01-15", "2025-03-20"]}
# Sample Output:
# 0   2025-01-15
# 1   2025-03-20
# Name: Date, dtype: datetime64[us]  (shows [ns] in older Pandas)
q(16)
df = pd.DataFrame({"Date": ["2025-01-15", "2025-03-20"]})
df["Date"] = pd.to_datetime(df["Date"])
print(df["Date"])

# Q17: Add a Computed Column
# Sample Input: {"Item": ["Pen", "Book"], "Price": [10, 200], "Qty": [5, 2]}
# Sample Output:
#    Item  Price  Qty  Total
# 0   Pen     10    5     50
# 1  Book    200    2    400
q(17)
df = pd.DataFrame({"Item": ["Pen", "Book"], "Price": [10, 200], "Qty": [5, 2]})
df["Total"] = df["Price"] * df["Qty"]
print(df)


#4. DATA INTEGRATION

# Q18: Merge Two Tables
# Sample Input: students = {"id": [1, 2, 3], "name": ["Ann", "Bob", "Cara"]}, marks = {"id": [1, 2, 3], "marks": [80, 70, 90]}
# Sample Output:
#    id  name  marks
# 0   1   Ann     80
# 1   2   Bob     70
# 2   3  Cara     90
q(18)
students = pd.DataFrame({"id": [1, 2, 3], "name": ["Ann", "Bob", "Cara"]})
marks = pd.DataFrame({"id": [1, 2, 3], "marks": [80, 70, 90]})
print(pd.merge(students, marks, on="id"))

# Q19: Stack Two Tables with concat
# Sample Input: a = {"Item": ["Pen"], "Sales": [10]}, b = {"Item": ["Book"], "Sales": [20]}
# Sample Output:
#    Item  Sales
# 0   Pen     10
# 1  Book     20
q(19)
a = pd.DataFrame({"Item": ["Pen"], "Sales": [10]})
b = pd.DataFrame({"Item": ["Book"], "Sales": [20]})
print(pd.concat([a, b], ignore_index=True))

# Q20: Join Two Tables by Index
# Sample Input: left = {"Name": ["Ann", "Bob"]}, right = {"Age": [25, 30]}
# Sample Output:
#   Name  Age
# 0  Ann   25
# 1  Bob   30
q(20)
left = pd.DataFrame({"Name": ["Ann", "Bob"]})
right = pd.DataFrame({"Age": [25, 30]})
print(left.join(right))


#5. DATA ANALYSIS
# Q21: Summary Statistics
# Sample Input: {"Marks": [60, 70, 80, 90]}
# Sample Output:
# 75.0
# 12.909944487358056
q(21)
df = pd.DataFrame({"Marks": [60, 70, 80, 90]})
print(df["Marks"].mean())
print(df["Marks"].std())

# Q22: Group and Sum
# Sample Input: {"category": ["A", "B", "A", "B"], "sales": [10, 20, 30, 40]}
# Sample Output:
# category
# A    40
# B    60
# Name: sales, dtype: int64
q(22)
df = pd.DataFrame({"category": ["A", "B", "A", "B"], "sales": [10, 20, 30, 40]})
print(df.groupby("category")["sales"].sum())

# Q23: Correlation
# Sample Input: {"Hours": [1, 2, 3, 4], "Marks": [50, 60, 70, 80]}
# Sample Output:
#        Hours  Marks
# Hours    1.0    1.0
# Marks    1.0    1.0
q(23)
df = pd.DataFrame({"Hours": [1, 2, 3, 4], "Marks": [50, 60, 70, 80]})
print(df.corr())

# Q24: Pivot Table
# Sample Input: {"Class": ["A", "A", "B", "B"], "Subject": ["Math", "Sci", "Math", "Sci"], "Marks": [80, 70, 60, 90]}
# Sample Output:
# Subject  Math   Sci
# Class
# A        80.0  70.0
# B        60.0  90.0
q(24)
df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Subject": ["Math", "Sci", "Math", "Sci"], "Marks": [80, 70, 60, 90]})
print(df.pivot_table(index="Class", columns="Subject", values="Marks", aggfunc="mean"))


#6. DATA VISUALIZATION

# Q25: Bar Chart with Matplotlib
# Sample Input: categories = ["A", "B", "C"], sales = [10, 25, 15]
# Sample Output: Saved matplotlib_chart.png
q(25)
plt.bar(["A", "B", "C"], [10, 25, 15])
plt.title("Sales by Category")
plt.savefig("matplotlib_chart.png")
plt.close()
print("Saved matplotlib_chart.png")

# Q26: Bar Chart with Seaborn
# Sample Input: {"category": ["A", "B", "C"], "sales": [10, 25, 15]}
# Sample Output: Saved seaborn_chart.png
q(26)
df = pd.DataFrame({"category": ["A", "B", "C"], "sales": [10, 25, 15]})
sns.barplot(data=df, x="category", y="sales")
plt.savefig("seaborn_chart.png")
plt.close()
print("Saved seaborn_chart.png")

# Q27: Interactive Chart with Plotly
# Sample Input: the same DataFrame
# Sample Output: Saved plotly_chart.html
q(27)
fig = px.bar(df, x="category", y="sales")
fig.write_html("plotly_chart.html")
print("Saved plotly_chart.html")

# Q28: Plot Directly from a DataFrame
# Sample Input: {"Day": [1, 2, 3, 4], "Sales": [5, 7, 6, 9]}
# Sample Output: Saved pandas_plot.png
q(28)
df = pd.DataFrame({"Day": [1, 2, 3, 4], "Sales": [5, 7, 6, 9]})
df.plot(x="Day", y="Sales")
plt.savefig("pandas_plot.png")
plt.close()
print("Saved pandas_plot.png")


# 7. DATA STORAGE 

# Q29: Save a DataFrame as CSV, Excel and JSON
# Sample Input: {"Name": ["Ann", "Bob"], "Age": [25, 30]}
# Sample Output: Saved file.csv, file.xlsx and file.json
q(29)
df = pd.DataFrame({"Name": ["Ann", "Bob"], "Age": [25, 30]})
df.to_csv("file.csv", index=False)
df.to_excel("file.xlsx", index=False)
df.to_json("file.json")
print("Saved file.csv, file.xlsx and file.json")

# Q30: Save to and Read from a SQLite Database
# Sample Input: the same DataFrame
# Sample Output:
#   Name  Age
# 0  Ann   25
# 1  Bob   30
q(30)
conn = sqlite3.connect("data.db")
df.to_sql("people", conn, if_exists="replace", index=False)
print(pd.read_sql("SELECT * FROM people", conn))
conn.close()