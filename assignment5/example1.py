import pandas as pd

# Sample DataFrame with missing values
data = {'Name': ['Amara', 'Yulia', None, 'David'],
        'Age': [24, 27, 22, None],
        'Score': [85, None, 88, 76]}
df = pd.DataFrame(data)
print('Original Dataframe')
print(df)

print(df.isna().sum())

# Find rows with missing data
df_missing = df[df.isna().any(axis=1)]
print(df_missing)

print("Dropped columns: ")
# Remove rows with missing data
df_dropped = df.dropna()
print(df_dropped)

print("Replacing columns: ")
df_filled = df.fillna({'Age': 0, 'Score': df['Score'].mean()})
print(df_filled)