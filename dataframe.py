import pandas as pd

data = {

    "Employee_ID": [101, 102, 103, 104],

    "Name": ["Rahul", "Kiran", "Arun", "Vijay"],

    "Department": ["IT", "HR", "Finance", "IT"],

    "Salary": [30000, 25000, 35000, 40000]

}

df = pd.DataFrame(data)

print(df)