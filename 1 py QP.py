import pandas as pd

# Create employees DataFrame manually
data = {
    'employee_id': [101, 102, 103, 104, 105, 106],
    'employee_name': ['Asha', 'Ravi', 'Meena', 'Kiran', 'Anil', 'Divya'],
    'department_id': [10, 20, 10, 30, 20, 40]
}

employees = pd.DataFrame(data)

# Select distinct department IDs
distinct_departments = employees['department_id'].drop_duplicates()

print("Distinct Department IDs:")
print(distinct_departments)
