# Data Analysis Project with Pandas
import pandas as pd

# Create a simple table of student grades
data = {
    'Name': ['Ahmed', 'Sara', 'Khalid', 'Noor'],
    'Math': [85, 92, 78, 95],
    'Science': [88, 90, 82, 98],
    'English': [90, 85, 80, 96]
}

df = pd.DataFrame(data)
print("=== Student Grades ===")
print(df)

print("\n=== Average Grades ===")
print(df[['Math', 'Science', 'English']].mean())

print("\n=== Highest Score ===")
print(df[['Math', 'Science', 'English']].max()) 
