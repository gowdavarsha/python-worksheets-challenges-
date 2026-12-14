import pandas as pd
import polars as pl


def q(n):
    print(f"\n--- Q{n} ---")


#PANDAS

# Q1: Create a DataFrame from a Dictionary
# Sample Input: data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
# Sample Output:
#     Name  Age
# 0  Alice   25
# 1    Bob   30
q(1)
data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
df = pd.DataFrame(data)
print(df)

# Q2: Create a Series
# Sample Input: marks = [90, 80, 70]
# Sample Output:
# 0    90
# 1    80
# 2    70
# dtype: int64
q(2)
marks = pd.Series([90, 80, 70])
print(marks)

# Q3: Read Data from a CSV File
# Sample Input: data.csv with the lines "Name,Age", "Alice,25", "Bob,30"
# Sample Output:
#     Name  Age
# 0  Alice   25
# 1    Bob   30
q(3)
with open("data.csv", "w") as file:
    file.write("Name,Age\nAlice,25\nBob,30\n")
df_csv = pd.read_csv("data.csv")
print(df_csv)

# Q4: Access a Column
# Sample Input: df = {"Name": ["Alice", "Bob", "Cara", "Dan"], "Age": [25, 30, 35, 22]}
# Sample Output:
# 0    Alice
# 1      Bob
# 2     Cara
# 3      Dan
# Name: Name, dtype: object  (newer Pandas shows str)
q(4)
df = pd.DataFrame({"Name": ["Alice", "Bob", "Cara", "Dan"], "Age": [25, 30, 35, 22]})
print(df["Name"])

# Q5: Access a Row by Position
# Sample Input: the same df
# Sample Output:
# Name    Alice
# Age        25
# Name: 0, dtype: object
q(5)
print(df.iloc[0])

# Q6: Access One Value
# Sample Input: the same df
# Sample Output: 30
q(6)
print(df.loc[1, "Age"])

# Q7: Summary Statistics
# Sample Input: the same df
# Sample Output: a table with count, mean, std, min, 25%, 50%, 75%, max for Age
q(7)
print(df.describe())

# Q8: Data Info
# Sample Input: the same df
# Sample Output: a summary listing the columns Name and Age with their types
q(8)
df.info()

# Q9: Find Missing Values
# Sample Input: {"Name": ["Alice", "Bob", None], "Age": [25, None, 30]}
# Sample Output:
# Name    1
# Age     1
# dtype: int64
q(9)
df_missing = pd.DataFrame({"Name": ["Alice", "Bob", None], "Age": [25, None, 30]})
print(df_missing.isnull().sum())

# Q10: Column Operation
# Sample Input: the df from Q4
# Sample Output:
#     Name  Age
# 0  Alice   26
# 1    Bob   31
# 2   Cara   36
# 3    Dan   23
q(10)
df["Age"] = df["Age"] + 1
print(df)

# Q11: Boolean Column
# Sample Input: the df from Q10
# Sample Output:
#     Name  Age  Senior
# 0  Alice   26   False
# 1    Bob   31    True
# 2   Cara   36    True
# 3    Dan   23   False
q(11)
df["Senior"] = df["Age"] > 28
print(df)

# Q12: Filter Rows
# Sample Input: the df from Q11
# Sample Output:
#    Name  Age  Senior
# 1   Bob   31    True
# 2  Cara   36    True
q(12)
df_filtered = df[df["Age"] > 28]
print(df_filtered)

# Q13: Grouping and Aggregation
# Sample Input: the df from Q11
# Sample Output:
# Senior
# False    24.5
# True     33.5
# Name: Age, dtype: float64
q(13)
grouped = df.groupby("Senior")["Age"].mean()
print(grouped)

# Q14: Merge Two DataFrames
# Sample Input: df1 = {"ID": [1, 2, 3], "Name": ["Alice", "Bob", "Cara"]}, df2 = {"ID": [1, 2, 4], "Salary": [50000, 60000, 70000]}
# Sample Output:
#    ID   Name  Salary
# 0   1  Alice   50000
# 1   2    Bob   60000
q(14)
df1 = pd.DataFrame({"ID": [1, 2, 3], "Name": ["Alice", "Bob", "Cara"]})
df2 = pd.DataFrame({"ID": [1, 2, 4], "Salary": [50000, 60000, 70000]})
merged_df = pd.merge(df1, df2, on="ID")
print(merged_df)

# Q15: Group and Sum
# Sample Input: {"Dept": ["IT", "HR", "IT", "HR"], "Salary": [50, 40, 60, 45]}
# Sample Output:
# Dept
# HR     85
# IT    110
# Name: Salary, dtype: int64
q(15)
emp = pd.DataFrame({"Dept": ["IT", "HR", "IT", "HR"], "Salary": [50, 40, 60, 45]})
print(emp.groupby("Dept")["Salary"].sum())


#POLARS

# Q16: Create a Polars DataFrame
# Sample Input: data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
# Sample Output: a table with the columns Name and Age and 2 rows
q(16)
data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
pl_df = pl.DataFrame(data)
print(pl_df)

# Q17: Access a Column in Polars
# Sample Input: the df from Q16
# Sample Output: a Series called Name with Alice and Bob
q(17)
print(pl_df["Name"])

# Q18: Access a Row in Polars
# Sample Input: the df from Q16
# Sample Output: ('Alice', 25)
q(18)
print(pl_df.row(0))

# Q19: Summary Statistics in Polars
# Sample Input: the df from Q16
# Sample Output: a table with count, null_count, mean, std, min, max and more for each column
q(19)
print(pl_df.describe())

# Q20: Filter Rows in Polars
# Sample Input: the df from Q16
# Sample Output: a table with only Bob, 30
q(20)
print(pl_df.filter(pl.col("Age") > 28))

# Q21: Expressions with select
# Sample Input: the df from Q16
# Sample Output: a table with Age = 26, 31 and Name = Alice, Bob
q(21)
print(pl_df.select([pl.col("Age") + 1, pl.col("Name")]))

# Q22: Lazy Evaluation
# Sample Input: the df from Q16
# Sample Output: a table with Age = 26, 31 and Name = Alice, Bob
q(22)
lazy_df = pl_df.lazy()
result = lazy_df.select([pl.col("Age") + 1, pl.col("Name")]).collect()
print(result)

# Q23: Add a New Column in Polars
# Sample Input: the df from Q16
# Sample Output: a table with Name, Age and Senior = False, True
q(23)
pl_df = pl_df.with_columns((pl.col("Age") > 28).alias("Senior"))
print(pl_df)

# Q24: Grouping and Aggregation in Polars
# Sample Input: {"Name": ["Alice", "Bob", "Alice"], "Age": [25, 30, 35]}
# Sample Output: a table with Name and avg_age: Alice = 30.0, Bob = 30.0 (row order can vary)
q(24)
pl_group = pl.DataFrame({"Name": ["Alice", "Bob", "Alice"], "Age": [25, 30, 35]})
result = pl_group.group_by("Name").agg([pl.col("Age").mean().alias("avg_age")])
print(result)


#PANDAS vs POLARS

# Q25: Same Task in Both Libraries: Filter
# Sample Input: {"Name": ["Alice", "Bob", "Cara"], "Age": [25, 30, 35]}
# Sample Output: Bob and Cara from Pandas, then Bob and Cara from Polars
q(25)
people = {"Name": ["Alice", "Bob", "Cara"], "Age": [25, 30, 35]}
print(pd.DataFrame(people)[pd.DataFrame(people)["Age"] > 28])
print(pl.DataFrame(people).filter(pl.col("Age") > 28))

# Q26: Use Both Libraries in One Project
# Sample Input: the same people data
# Sample Output:
# 30.0
# 30.0
q(26)
print(pd.DataFrame(people)["Age"].mean())
print(pl.DataFrame(people)["Age"].mean())

# Q27: Which library is implemented in Rust, supports lazy evaluation, and is better for large datasets?
# Answer: Polars. It is written in Rust, supports lazy evaluation and multi-threading, and is faster with a lower memory footprint on large datasets.

# Q28: What are the main data structures in Pandas, and can both libraries be used in the same project?
# Answer: The main data structures in Pandas are Series (a one-dimensional labeled array) and DataFrame (a two-dimensional labeled table). Yes, both libraries can be used in the same project, for example Pandas for plotting and small data and Polars for big data.