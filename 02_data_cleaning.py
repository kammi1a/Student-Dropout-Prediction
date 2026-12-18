import pandas as pd

df = pd.read_csv("data/students_raw.csv")

print("Original shape:", df.shape)

# Check missing values
print("\nMissing values:", df.isnull().sum().sum())

# Check duplicates
print("Duplicates:", df.duplicated().sum())

# Check data types
print("\nData types:")
print(df.dtypes)

# Clean column names
df.columns = df.columns.str.strip()
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

# Add student ID
df.insert(0, "student_id", range(1, len(df) + 1))

# Save cleaned data
df.to_csv("data/students_clean.csv", index=False)

print("\nCleaned shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nCleaned dataset saved successfully!")