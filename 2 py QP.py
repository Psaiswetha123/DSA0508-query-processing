import pandas as pd

# Create job history DataFrame manually
data = {
    'employee_id': [101, 102, 101, 103, 104, 101, 102, 105],
    'job_id': ['IT_PROG', 'HR_REP', 'SA_REP', 'IT_PROG', 'MK_REP', 'FI_MGR', 'HR_MGR', 'IT_PROG']
}

job_history = pd.DataFrame(data)

# Count number of jobs per employee
job_count = job_history.groupby('employee_id').size()

# Select employees with two or more past jobs
employees_multiple_jobs = job_count[job_count >= 2].index

print("Employee IDs with two or more past jobs:")
print(list(employees_multiple_jobs))
