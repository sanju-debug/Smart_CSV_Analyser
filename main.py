import pandas as pd
##Read CSV
df = pd.read_csv("Teen_Mental_Health_Dataset.csv")

##shows rows and columns
print("\nRows and columns")
print(df.shape)

##show columnn names
print("\n column names")

print(df.columns)

##missing values
print("\nMissing values")
print(df.isnull().sum())

## Statistics
print("\Statictics values")
print(df.describe())

##datatypes
print("\Data types")
print(df.dtypes)

##sorted by Age
sorted_age = df.sort_values(by="age",ascending = False)
print("\nSorted by age")
print(sorted_age)

##cleaned Data
cleaned_df = df.dropna()
print("cleaned data")
print(cleaned_df)

##export files
cleaned_df.to_csv("cleaneddata.csv",index = False)
print("\nCSV exported")