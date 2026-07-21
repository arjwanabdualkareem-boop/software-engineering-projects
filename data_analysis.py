import pandas as pd

# Read the grades from CSV file
df = pd.read_csv('grades.csv')

print("--- Student Grades Analysis ---")
print(df)
print("\n--- Averages ---")
print(df[['Math', 'Science', 'English']].mean())

print("\n--- Top Student in Math ---")
top_math = df.loc[df['Math'].idxmax()]
print(f"{top_math['Student']} with {top_math['Math']} in Math")
