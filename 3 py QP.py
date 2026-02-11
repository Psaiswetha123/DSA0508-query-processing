import pandas as pd
data = {
    'job_id': ['IT_PROG', 'HR_REP', 'SA_REP', 'MK_REP', 'FI_MGR'],
    'job_title': ['Programmer', 'HR Representative', 'Sales Representative',
                  'Marketing Representative', 'Finance Manager'],
    'min_salary': [4000, 3000, 2500, 3500, 6000],
    'max_salary': [10000, 7000, 8000, 9000, 15000]
}

jobs = pd.DataFrame(data)
jobs_desc = jobs.sort_values(by='job_title', ascending=False)

print("Job details in descending order of job title:")
print(jobs_desc)
