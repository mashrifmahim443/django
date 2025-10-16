"""
Script to create a sample Excel file for testing the application
"""
import pandas as pd
import os

# Create sample data
data = {
    'Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson'],
    'Age': [25, 30, 35, 28, 42],
    'Email': ['john@example.com', 'jane@example.com', 'bob@example.com', 'alice@example.com', 'charlie@example.com'],
    'Department': ['IT', 'HR', 'Finance', 'IT', 'Marketing'],
    'Salary': [50000, 60000, 70000, 55000, 65000],
    'Start Date': ['2020-01-15', '2019-03-20', '2018-06-10', '2021-02-01', '2017-09-05']
}

# Create DataFrame
df = pd.DataFrame(data)

# Create sample directory if it doesn't exist
sample_dir = 'sample_files'
if not os.path.exists(sample_dir):
    os.makedirs(sample_dir)

# Save as Excel file
excel_file = os.path.join(sample_dir, 'sample_employees.xlsx')
df.to_excel(excel_file, index=False)

print(f"Sample Excel file created: {excel_file}")
print("You can use this file to test the Excel upload functionality.")
