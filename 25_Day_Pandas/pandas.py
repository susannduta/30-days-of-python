import pandas as pd

# 1. Read the hacker_news.csv file from data directory
# (Assuming the file is stored at 'data/hacker_news.csv' or in the root directory)
file_path = "C:\Users\admin\OneDrive\Desktop\dsa1080\30-Days-Of-Python\files\csv_example.csv"
df = pd.read_csv(file_path)

# 2. Get the first five rows
print("=== FIRST 5 ROWS ===")
print(df.head())

# 3. Get the last five rows
print("\n=== LAST 5 ROWS ===")
print(df.tail())

# 4. Get the title column as pandas series
titles = df["title"]
print("\n=== TITLE COLUMN (SERIES) ===")
print(titles.head())

# 5. Count the number of rows and columns
rows, cols = df.shape
print(f"\n=== DATASET SHAPE ===")
print(f"Total Rows: {rows}")
print(f"Total Columns: {cols}")

# 5a. Filter the titles which contain 'python' (case-insensitive)
python_titles = df[
    df["title"].str.contains("python", case=False, na=False)
]
print(f"\n=== TITLES CONTAINING 'PYTHON' ({len(python_titles)} found) ===")
print(python_titles[["title", "num_points", "num_comments"]].head())

# 5b. Filter the titles which contain 'JavaScript' (case-insensitive)
js_titles = df[
    df["title"].str.contains("javascript", case=False, na=False)
]
print(f"\n=== TITLES CONTAINING 'JAVASCRIPT' ({len(js_titles)} found) ===")
print(js_titles[["title", "num_points", "num_comments"]].head())

# 5c. Explore the data and make sense of it
print("\n=== DATASET SUMMARY INFO ===")
print(df.info())

print("\n=== DESCRIPTIVE STATISTICS ===")
print(df.describe())